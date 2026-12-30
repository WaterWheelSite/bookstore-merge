#!/usr/bin/env python3
"""Validate storybook-schema/1 and solve every Binding Press recipe (stdlib only)."""
from __future__ import annotations

import heapq
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
BOOKS_PATH = ROOT / ".docs" / "gameplan" / "data" / "books.json"

EXPECTED_LEVELS = {
    "BOOK-01": "LVL-01-01",
    "BOOK-02": "LVL-01-02",
    "BOOK-03": "LVL-02-01",
    "BOOK-04": "LVL-02-02",
    "BOOK-05": "LVL-03-01",
    "BOOK-06": "LVL-03-02",
    "BOOK-07": "LVL-04-01",
    "BOOK-08": "LVL-04-02",
}
EXPECTED_CHAPTERS = {
    "CH-01": ["BOOK-01", "BOOK-02"],
    "CH-02": ["BOOK-03", "BOOK-04"],
    "CH-03": ["BOOK-05", "BOOK-06"],
    "CH-04": ["BOOK-07", "BOOK-08"],
}
TIERS = {"Tutorial", "Easy", "Medium", "Hard", "Expert", "Relax"}
TYPES = {"tutorial", "standard", "relief", "finale"}


class BookError(ValueError):
    pass


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise BookError(msg)


def base_leaves(tier: int) -> int:
    return 2 ** (tier - 1)


def folds_for_tier(tier: int) -> int:
    return base_leaves(tier) - 1


def validate_book_shape(book: dict, capacity: int, tier_max: int) -> None:
    bid = book.get("id", "<missing>")
    require(bid in EXPECTED_LEVELS, f"{bid}: unexpected book id")
    require(book.get("level_id") == EXPECTED_LEVELS[bid], f"{bid}: level id must be {EXPECTED_LEVELS[bid]}")
    require(book.get("chapter") in EXPECTED_CHAPTERS, f"{bid}: unknown chapter")
    require(book.get("tier") in TIERS, f"{bid}: bad tier")
    require(book.get("type") in TYPES, f"{bid}: bad type")
    require(book.get("world", "").startswith("WLD-"), f"{bid}: missing world id")
    require(isinstance(book.get("par_folds"), int) and book["par_folds"] > 0, f"{bid}: bad par_folds")
    require(isinstance(book.get("target_seconds"), int) and book["target_seconds"] > 0, f"{bid}: bad target_seconds")
    require(0 < book.get("target_first_try", 0) <= 1, f"{bid}: bad target_first_try")

    threads = book.get("threads", [])
    require(len(threads) >= 3, f"{bid}: at least three threads required")
    thread_keys = [t.get("key") for t in threads]
    require(len(thread_keys) == len(set(thread_keys)), f"{bid}: duplicate thread key")
    for t in threads:
        require(isinstance(t.get("name"), str) and t["name"], f"{bid}: thread {t.get('key')} missing name")
        require(isinstance(t.get("glyph"), str) and t["glyph"], f"{bid}: thread {t.get('key')} missing glyph")

    pages = book.get("pages", [])
    require(len(pages) == 4, f"{bid}: expected exactly 4 story pages, got {len(pages)}")
    page_ids = [p.get("id") for p in pages]
    require(len(set(page_ids)) == 4, f"{bid}: duplicate page id")
    page_combos = [(p.get("thread"), p.get("tier")) for p in pages]
    require(len(set(page_combos)) == 4, f"{bid}: duplicate (thread,tier) would make Contents Card slots ambiguous")
    for p in pages:
        require(p.get("id", "").startswith(f"PAGE-{bid[-2:]}-"), f"{bid}: page id prefix mismatch: {p.get('id')}")
        require(p.get("thread") in thread_keys, f"{bid}: page {p.get('id')} uses unknown thread")
        require(isinstance(p.get("tier"), int) and 2 <= p["tier"] <= tier_max, f"{bid}: page {p.get('id')} tier must be 2..{tier_max}")
        require(isinstance(p.get("name"), str) and p["name"], f"{bid}: page {p.get('id')} missing name")
        require(p.get("gate", "").startswith(f"WEAVE-{bid[-2:]}-"), f"{bid}: page {p.get('id')} has bad gate")

    gates = book.get("weave_gates", [])
    require(len(gates) == 3, f"{bid}: expected 3 weave gates")
    gate_ids = [g.get("id") for g in gates]
    require(len(set(gate_ids)) == 3, f"{bid}: duplicate gate id")
    require(gate_ids == [f"WEAVE-{bid[-2:]}-A", f"WEAVE-{bid[-2:]}-B", f"WEAVE-{bid[-2:]}-C"], f"{bid}: gate ids must be A,B,C")
    used_pages: list[str] = []
    for gi, g in enumerate(gates):
        require(g.get("act") == gi + 1, f"{bid}/{g.get('id')}: act must be {gi + 1}")
        require(0.05 < g.get("x_fraction", -1) < 0.95, f"{bid}/{g.get('id')}: x_fraction out of range")
        require(isinstance(g.get("clue"), str) and 8 <= len(g["clue"]) <= 100, f"{bid}/{g.get('id')}: clue missing or too long")
        require(isinstance(g.get("restoration"), str) and len(g["restoration"]) >= 12, f"{bid}/{g.get('id')}: restoration missing")
        sol = g.get("solution", [])
        require(len(sol) == (2 if g["id"].endswith("-C") else 1), f"{bid}/{g['id']}: wrong solution length")
        require(len(set(sol)) == len(sol), f"{bid}/{g['id']}: duplicate page in solution")
        for pid in sol:
            require(pid in page_ids, f"{bid}/{g['id']}: unknown solution page {pid}")
            page = next(p for p in pages if p["id"] == pid)
            require(page["gate"] == g["id"], f"{bid}/{g['id']}: page {pid} declares gate {page['gate']}")
        used_pages.extend(sol)
    require(sorted(used_pages) == sorted(page_ids), f"{bid}: weave gates must use each of the 4 pages exactly once")

    queue = book.get("queue", [])
    require(len(queue) >= 10, f"{bid}: queue too short")
    qcounter: Counter[tuple[str, int]] = Counter()
    for item in queue:
        require(isinstance(item, list) and len(item) == 2, f"{bid}: queue item must be [thread,tier]")
        thread, tier = item
        require(thread in thread_keys, f"{bid}: queue uses unknown thread {thread}")
        require(tier == 1, f"{bid}: authored queue must start every leaf at tier 1")
        qcounter[(thread, tier)] += 1
    required: Counter[str] = Counter()
    for p in pages:
        required[p["thread"]] += base_leaves(p["tier"])
    for thread in thread_keys:
        require(qcounter[(thread, 1)] >= required[thread], f"{bid}: thread {thread} has {qcounter[(thread, 1)]} leaves, needs {required[thread]}")
    decoys = len(queue) - sum(required.values())
    require(decoys >= 0, f"{bid}: negative decoy count")
    require(len(queue) > capacity - 2 or bid == "BOOK-01", f"{bid}: queue must exercise tray capacity")

    expected_par = sum(folds_for_tier(p["tier"]) for p in pages)
    require(book["par_folds"] == expected_par, f"{bid}: par_folds {book['par_folds']} must equal mathematical minimum {expected_par}")
    require(capacity == 12, "global tray capacity must be 12")


def stars_for(folds: int, par: int) -> int:
    if folds <= par:
        return 3
    if folds <= par + 2:
        return 2
    return 1


def solve_press(book: dict, capacity: int, tier_max: int, max_states: int = 500_000) -> dict:
    """Dijkstra over (tray, stack, remaining card) minimizing folds. No shelving is needed for the minimum-fold proof."""
    threads = [t["key"] for t in book["threads"]]
    tidx = {k: i for i, k in enumerate(threads)}
    nt = len(threads)
    # leaf index = thread_index * tier_max + (tier - 1)
    def li(thread: str, tier: int) -> int:
        return tidx[thread] * tier_max + (tier - 1)

    pages = book["pages"]
    page_info = [(li(p["thread"], p["tier"]), p["id"]) for p in pages]
    stack0 = tuple(li(t, tier) for t, tier in book["queue"])
    tray0 = (0,) * (nt * tier_max)
    card0 = (1 << len(pages)) - 1  # remaining pages bitmask

    start = (tray0, stack0, card0)
    best: dict[tuple, int] = {start: 0}
    parent: dict[tuple, tuple | None] = {start: None}
    action: dict[tuple, tuple | None] = {start: None}
    heap: list[tuple[int, int, tuple]] = [(0, 0, start)]
    counter = 0
    expanded = 0

    def push(new_state: tuple, new_folds: int, from_state: tuple, act: tuple) -> None:
        nonlocal counter
        if new_folds < best.get(new_state, 10**9):
            best[new_state] = new_folds
            parent[new_state] = from_state
            action[new_state] = act
            counter += 1
            heapq.heappush(heap, (new_folds, counter, new_state))

    goal_state = None
    while heap:
        folds, _, state = heapq.heappop(heap)
        if folds != best.get(state):
            continue
        tray, stack, card = state
        if card == 0:
            goal_state = state
            break
        expanded += 1
        require(expanded <= max_states, f"{book['id']}: solver exceeded {max_states} states")
        tray_count = sum(tray)

        # Draw top leaf.
        if stack and tray_count < capacity:
            leaf = stack[0]
            new_tray = list(tray)
            new_tray[leaf] += 1
            push((tuple(new_tray), stack[1:], card), folds, state, ("draw", threads[leaf // tier_max], (leaf % tier_max) + 1))

        # Merge identical thread+tier leaves while tier < tier_max.
        for t in range(nt):
            for tier in range(1, tier_max):
                idx = t * tier_max + (tier - 1)
                if tray[idx] >= 2:
                    new_tray = list(tray)
                    new_tray[idx] -= 2
                    new_tray[idx + 1] += 1
                    push((tuple(new_tray), stack, card), folds + 1, state, ("merge", threads[t], tier))

        # Bind a required page.
        for pi, (leaf, pid) in enumerate(page_info):
            if card & (1 << pi) and tray[leaf] >= 1:
                new_tray = list(tray)
                new_tray[leaf] -= 1
                push((tuple(new_tray), stack, card & ~(1 << pi)), folds, state, ("bind", pid))

    require(goal_state is not None, f"{book['id']}: unsolvable within {capacity} tray slots and {max_states} states")

    plan: list[dict] = []
    cur = goal_state
    while parent[cur] is not None:
        act = action[cur]
        assert act is not None
        prev = parent[cur]
        assert prev is not None
        plan.append({"op": act[0], "arg": act[1], "tier": act[2] if len(act) > 2 else None, "folds_after": best[cur], "tray_before": sum(prev[0])})
        cur = prev
    plan.reverse()
    require(len(plan) > 0 and plan[-1]["op"] == "bind", f"{book['id']}: plan must end by binding a page")
    return {
        "min_folds": best[goal_state],
        "plan": plan,
        "states_expanded": expanded,
        "draws": sum(1 for p in plan if p["op"] == "draw"),
        "merges": sum(1 for p in plan if p["op"] == "merge"),
        "binds": sum(1 for p in plan if p["op"] == "bind"),
        "max_tray": max((p["tray_before"] for p in plan), default=0),
    }


def verify(books_path: Path = BOOKS_PATH) -> dict:
    data = json.loads(books_path.read_text(encoding="utf-8"))
    require(data.get("schema") == "storybook-schema/1", "bad schema id")
    require(data.get("version") == 1, "bad schema version")
    capacity = data.get("tray_capacity")
    tier_max = data.get("tier_max")
    require(capacity == 12, "tray_capacity must be 12")
    require(tier_max == 3, "tier_max must be 3")
    chapters = data.get("chapters", [])
    require(len(chapters) == 4, "expected 4 chapters")
    for ch in chapters:
        require(EXPECTED_CHAPTERS.get(ch.get("id")) == ch.get("books"), f"chapter {ch.get('id')}: book list mismatch")
        require([b.get("id") for b in data.get("books", []) if b.get("chapter") == ch["id"]] == ch["books"], f"chapter {ch['id']}: books not in order")
    books = data.get("books", [])
    require(len(books) == 8, f"expected 8 books, got {len(books)}")
    require([b.get("id") for b in books] == list(EXPECTED_LEVELS), "books must be BOOK-01..BOOK-08 in order")
    for b in books:
        validate_book_shape(b, capacity, tier_max)

    results = {}
    for b in books:
        res = solve_press(b, capacity, tier_max)
        require(res["min_folds"] == b["par_folds"], f"{b['id']}: solver found {res['min_folds']} folds, par is {b['par_folds']}")
        require(res["max_tray"] <= capacity, f"{b['id']}: plan exceeds tray capacity")
        require(res["binds"] == 4, f"{b['id']}: plan must bind exactly 4 pages")
        require(stars_for(b["par_folds"], b["par_folds"]) == 3, f"{b['id']}: par must yield 3 stars")
        require(stars_for(b["par_folds"] + 1, b["par_folds"]) == 2, f"{b['id']}: par+1 must yield 2 stars")
        require(stars_for(b["par_folds"] + 2, b["par_folds"]) == 2, f"{b['id']}: par+2 must yield 2 stars")
        require(stars_for(b["par_folds"] + 3, b["par_folds"]) == 1, f"{b['id']}: par+3 must yield 1 star")
        results[b["id"]] = res

    page_count = sum(len(b["pages"]) for b in books)
    gate_count = sum(len(b["weave_gates"]) for b in books)
    fragment_count = sum(len(b["queue"]) for b in books)
    chapter_books = defaultdict(int)
    for b in books:
        chapter_books[b["chapter"]] += 1
    require(all(v == 2 for v in chapter_books.values()), "each chapter must have exactly 2 books")
    require(page_count == 32, "expected 32 pages")
    require(gate_count == 24, "expected 24 weave gates")
    return {
        "books": len(books),
        "chapters": len(chapters),
        "pages": page_count,
        "gates": gate_count,
        "fragments": fragment_count,
        "plans": results,
        "replays": [{"id": b["level_id"], "book": b["id"], "min_folds": results[b["id"]]["min_folds"]} for b in books],
    }


def canonical_text(book: dict, plan: Iterable[dict]) -> str:
    parts = []
    for step in plan:
        if step["op"] == "draw":
            parts.append(f"draw {step['arg']}")
        elif step["op"] == "merge":
            parts.append(f"merge {step['arg']}-t{step['arg']}x2")
        else:
            parts.append(f"bind {step['arg']}")
    return "; ".join(parts)


if __name__ == "__main__":
    try:
        result = verify()
    except BookError as exc:
        print(f"FAIL: {exc}")
        sys.exit(1)
    except Exception as exc:  # noqa: BLE001
        print(f"FAIL: unexpected error: {exc}")
        sys.exit(1)
    for row in result["replays"]:
        plan = result["plans"][row["book"]]["plan"]
        print(f"  {row['book']} / {row['id']}: par {row['min_folds']} folds, {len(plan)} actions, max tray {result['plans'][row['book']]['max_tray']}")
    print(f"PASS: {result['books']} books, {result['chapters']} chapters, {result['pages']} pages, {result['gates']} weave gates, {result['fragments']} starting fragments")
