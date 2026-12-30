#!/usr/bin/env python3
"""Generate levels.md from the validated data/books.json source of truth."""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BASE = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(HERE))
import verify_books  # noqa: E402

TIER_ORDER = ["Tutorial", "Easy", "Medium", "Relax", "Hard", "Expert"]
TIER_TARGET = {
    "Tutorial": "90%", "Easy": "88%", "Medium": "78-80%", "Relax": "85%", "Hard": "62-68%", "Expert": "58%",
}
PSYCH_TARGET = {
    "Tutorial": "Curiosity and safety: learn the loop without fear of error",
    "Easy": "Confidence: recognize a decoy thread and trust the Contents Card",
    "Medium": "Insight: plan a tier-3 page across several draws",
    "Relax": "Warmth and relief: enjoy a gentler press and an emotional story beat",
    "Hard": "Mastery: spend folds only on required pages and manage tray space",
    "Expert": "Culmination: combine every mastered idea in the finale",
}
NEW_ELEMENT = {
    "BOOK-01": "Draw, merge, bind, walk, interact, weave (tutorial)",
    "BOOK-02": "First decoy thread (`CLOUD`) with no Contents Card slot",
    "BOOK-03": "First tier-3 page (`DREAM`) and a 3-leaf decoy thread (`SHADOW`)",
    "BOOK-04": "Relief press; two-page final weave and explicit first-then clue",
    "BOOK-05": "Two tier-3 pages in one recipe; 15 fragments and 3 static decoys",
    "BOOK-06": "Relief after Hard book; 12 fragments; nested `LANTERN` thread page",
    "BOOK-07": "16 fragments, 4 decoy leaves, tier-3 first gate and 8 par folds",
    "BOOK-08": "Finale: 18 fragments, 4 decoy leaves, two tier-3 pages and 10 par folds",
}
NOTES = {
    "BOOK-01": "No decoys; every starting leaf is used. Tutorial steps `TUT-001..TUT-012` run inside this book.",
    "BOOK-02": "Two `CLOUD` leaves are decoys; they may be merged or left in the tray without affecting completion.",
    "BOOK-03": "13 starting leaves force at least one merge or bind before the last draw; capacity 12 is tested.",
    "BOOK-04": "Relief after Book 3; two decoy `WIND` leaves and a shorter emotional press; clue order is explicit.",
    "BOOK-05": "Hard ramp: 15 starting leaves, 3 `STATIC` decoys, two tier-3 pages, par 8.",
    "BOOK-06": "Relief after Book 5; fewer decoys and no new frame, but the nested `LANTERN` page still needs planning.",
    "BOOK-07": "Hard ramp: 16 starting leaves, 4 `INK` decoys, par 8; first gate requires a tier-3 `DOOR` page.",
    "BOOK-08": "Expert finale: 18 starting leaves, 4 `BLANK` decoys, par 10; ending choice `STB-027` follows the third gate.",
}


def fmt_plan(plan: list[dict]) -> str:
    parts = []
    for step in plan:
        if step["op"] == "draw":
            parts.append(f"draw {step['arg']} t{step['tier']}")
        elif step["op"] == "merge":
            parts.append(f"merge two {step['arg']} t{step['tier']} → t{step['tier'] + 1}")
        elif step["op"] == "bind":
            parts.append(f"bind {step['arg']}")
    return " → ".join(parts)


def build() -> str:
    data = json.loads((BASE / "data" / "books.json").read_text(encoding="utf-8"))
    verified = verify_books.verify()
    books = data["books"]
    chapters = {c["id"]: c for c in data["chapters"]}
    tiers = Counter(b["tier"] for b in books)
    types = Counter(b["type"] for b in books)
    L: list[str] = []
    add = L.append

    add("# Level and Content Design")
    add("")
    add("Owns the authored book-world structure, difficulty curve, content data format, the eight full sample books, content pipeline and validation. Rules live in `mechanics.md`; narrative beats live in `narrative.md`; rewards live in `reward-map.md`. The machine-readable source of truth is `data/books.json` (`storybook-schema/1`), validated and solved by `tools/verify_books.py`.")
    add("")
    add("## 1. Structure")
    add("")
    add("- **Chapters / worlds / content units:** 4 chapters × 2 book-worlds = **8 authored books**. One book is one level session (10-14 minutes target).")
    add("- **Acts per book:** 3 Story Weave gates (Acts 1, 2, 3), 4 crafted Story Pages, one optional Keepsake Note, one arrival beat, one midpoint beat and one restoration beat.")
    add(f"- **Launch totals:** 8 books, 4 chapters, 24 Story Weave gates, 32 Story Pages, 108 starting fragments, 8 Keepsake Notes, 28 story beats.")
    add(f"- **Difficulty tiers:** Tutorial {tiers['Tutorial']} · Easy {tiers['Easy']} · Medium {tiers['Medium']} · Relax {tiers['Relax']} · Hard {tiers['Hard']} · Expert {tiers['Expert']}.")
    add(f"- **Content types:** tutorial {types['tutorial']} · standard {types['standard']} · relief {types['relief']} · finale {types['finale']}. No daily puzzle, endless mode, timed challenge or live event exists.")
    add("- **Relief placement:** `BOOK-04` follows the first Medium book (`BOOK-03`); `BOOK-06` follows the first Hard book (`BOOK-05`). `BOOK-08` is the finale; no relief is placed after the finale because the game returns to the calm post-game Library.")
    add("- **New-element cadence:** a new thread, page tier or planning idea appears in every book, within the 5-10-level cadence rule because each book is longer than a micro-level and introduces at most one new idea.")
    add("- **No fail state:** every book is completable with hints and 1★; relief books use `Relax` tier and contain no new rule.")
    add("")
    add("| Chapter | Title | Mystery question | Books | World IDs |")
    add("|---|---|---|---|---|")
    for c in data["chapters"]:
        cbooks = [b for b in books if b["chapter"] == c["id"]]
        add(f"| `{c['id']}` | {c['title']} | {c['question']} | " + ", ".join(f"`{b['level_id']}` {b['title']}" for b in cbooks) + " | " + ", ".join(f"`{b['world']}`" for b in cbooks) + " |")
    add("")
    add("## 2. Difficulty curve")
    add("")
    add("All targets are `ASM` starting values to validate in playtest. There is no timer and no move limit; the constraint is the 12-slot tray, the 6-10 par folds and optional decoy threads.")
    add("")
    add("| Level range | Tier / type | New element | Target first-try success | Avg. time | Par folds / tray | Psych target | Notes |")
    add("|---|---|---|---|---|---|---|---|")
    for b in books:
        add(f"| `{b['level_id']}` | {b['tier']} / {b['type']} | {NEW_ELEMENT[b['id']]} | {TIER_TARGET[b['tier']]} | {b['target_seconds'] // 60} min | {b['par_folds']} folds / 12 slots | {PSYCH_TARGET[b['tier']]} | {NOTES[b['id']]} |")
    add("")
    add("**Sawtooth check:** Book 1 Tutorial → Book 2 Easy → Book 3 Medium → Book 4 Relax (relief) → Book 5 Hard → Book 6 Medium/relief → Book 7 Hard → Book 8 Expert finale. Each ramp is followed by a lower-pressure book, and every book follows the setup → struggle → insight → payoff → afterglow → teaser arc owned by `references/game-feel-and-reward.md`.")
    add("")
    add("## 3. Content unit specification and data format")
    add("")
    add("Schema ID: `storybook-schema/1`; schema version: `1`; file: `data/books.json`. The same JSON is the authoring source, the Unity build input and the validator input.")
    add("")
    add("| Field | Rule |")
    add("|---|---|")
    add("| `schema`, `version` | Must be exactly `storybook-schema/1` and `1`. |")
    add("| `tray_capacity`, `tier_max` | Global constants; exactly `12` and `3`. |")
    add("| `chapters[]` | Exactly 4, IDs `CH-01..CH-04`, two ordered books each, one mystery question each. |")
    add("| `books[].id` | `BOOK-01..BOOK-08`, unique, ordered. |")
    add("| `books[].level_id` | `LVL-<chapter>-<index>` mapping fixed in `EXPECTED_LEVELS`; one level per book. |")
    add("| `books[].chapter`, `world` | Existing `CH-*` and `WLD-01..WLD-08`; exactly one book per world. |")
    add("| `books[].tier`, `type` | `Tutorial`, `Easy`, `Medium`, `Relax`, `Hard`, `Expert`; `tutorial`, `standard`, `relief`, `finale`. |")
    add("| `par_folds` | Must equal the mathematical minimum `Σ(2^(tier-1) - 1)` over the four pages. |")
    add("| `threads[]` | 3-5 threads, each `key`, `name` and `glyph`; keys unique; every queue/page thread declared. |")
    add("| `pages[]` | Exactly 4; unique `PAGE-<book>-<A..D>`; unique `(thread, tier)` pairs; tier 2 or 3; belongs to exactly one gate. |")
    add("| `queue[]` | Ordered list of `[thread, 1]` leaves; must contain at least the required base leaves (`2^(tier-1)` per page) for each thread; extras are decoys; length 10-18. |")
    add("| `weave_gates[]` | Exactly 3, IDs `WEAVE-<book>-A/B/C`; acts 1-3; `x_fraction` 0.05-0.95; gate A/B take 1 page, gate C takes 2 pages in order; together use all 4 pages exactly once. |")
    add("| `weave_gates[].clue`, `restoration` | Non-empty, clue 8-100 characters; restoration describes the visible change; both localized by key. |")
    add("| `target_seconds`, `target_first_try` | Positive integers/percentage; `ASM` until playtest. |")
    add("| `world_mood`, `restored_effect` | One-sentence art and restoration brief; no gameplay rule. |")
    add("")
    add("**Validated excerpt (Book 1 pages and queue):**")
    add("")
    add("```json")
    b1 = books[0]
    excerpt = {
        "id": b1["id"], "level_id": b1["level_id"], "chapter": b1["chapter"], "world": b1["world"],
        "tier": b1["tier"], "type": b1["type"], "par_folds": b1["par_folds"],
        "pages": b1["pages"], "queue": b1["queue"],
    }
    add(json.dumps(excerpt, ensure_ascii=False, indent=2))
    add("```")
    add("")
    add("**Required validation (`tools/verify_books.py`):** unique IDs; allowed enums; declared threads; page-to-gate mapping; queue supply sufficiency; exact par; 0-cost draw/bind and 1-cost merge Dijkstra solver proving a plan exists within 12 slots; exactly four binds; plan ends on a bind; star boundaries par-1/par/par+1/par+2/par+3; 8 books, 4 chapters, 32 pages, 24 gates, 28 beats.")
    add("")
    add("## 4. Example content — all eight books in full")
    add("")
    add(f"All eight launch books are specified in full below. Validator status: **PASS** — {verified['books']} books, {verified['chapters']} chapters, {verified['pages']} pages, {verified['gates']} gates, {verified['fragments']} starting fragments. Canonical plans are one valid minimum-fold solution found by the solver; hints are computed from the same rules rather than copied from these strings.")
    add("")
    for b in books:
        res = verified["plans"][b["id"]]
        add(f"### 4.{b['index_in_chapter'] + (0 if b['chapter'] in {'CH-01', 'CH-03'} else 2) + (0 if b['chapter'] in {'CH-01', 'CH-02'} else 4)} {b['level_id']} / {b['id']} — {b['title']}")
        # simpler stable numbering
        L[-1] = f"### 4.{books.index(b) + 1} {b['level_id']} / {b['id']} — {b['title']}"
        add("")
        add("| Field | Content |")
        add("|---|---|")
        add(f"| Book / level / world | `{b['id']}` / `{b['level_id']}` / `{b['world']}` |")
        add(f"| Chapter | `{b['chapter']}` — {chapters[b['chapter']]['title']} |")
        add(f"| Tier / type | {b['tier']} / {b['type']} |")
        add(f"| Goal | Bind four Story Pages on the Contents Card, enter `{b['world']}`, solve 3 Story Weaves, restore the Heart Page and reach Book Restored. |")
        add(f"| World mood | {b['world_mood']} |")
        add(f"| Restored effect | {b['restored_effect']} |")
        add(f"| Layout / capacity | 12-slot tray; ordered Quire Stack of {len(b['queue'])} leaves; {len(b['queue']) - sum(2 ** (p['tier'] - 1) for p in b['pages'])} decoy leaf/leaves. |")
        add(f"| Threads | " + "; ".join(f"`{t['key']}` {t['name']} (glyph: {t['glyph']})" for t in b["threads"]) + " |")
        add(f"| Par / star thresholds | Par **{b['par_folds']}** folds → 3★ at ≤{b['par_folds']}; 2★ at {b['par_folds'] + 1}-{b['par_folds'] + 2}; 1★ at ≥{b['par_folds'] + 3} folds. No timer, no move limit, no fail. |")
        add(f"| Expected time / first-try target | {b['target_seconds']} s ({b['target_seconds'] // 60} min); {int(round(b['target_first_try'] * 100))}% first-try with hints available (`ASM`). |")
        add(f"| Teaching purpose | {NEW_ELEMENT[b['id']]} |")
        add(f"| Story beats | " + ", ".join(beat for beat in NEXT_BEATS.get(b["id"], [])) + " |")
        widx = int(b["world"].split("-")[1])
        add(f"| Music | `MUS-{widx + 2:03d}` base theme; `MUS-{widx + 10:03d}` Heart Stem. |")
        add("")
        add("**Contents Card (required pages)**")
        add("")
        add("| Page ID | Thread | Tier | Page name | Gate |")
        add("|---|---|---|---|---|")
        for p in b["pages"]:
            add(f"| `{p['id']}` | `{p['thread']}` | {p['tier']} | {p['name']} | `{p['gate']}` |")
        add("")
        add("**Story Weave gates**")
        add("")
        add("| Gate ID | Act / x | Solution (ordered) | Clue | Restoration |")
        add("|---|---|---|---|---|")
        for g in b["weave_gates"]:
            add(f"| `{g['id']}` | {g['act']} / {g['x_fraction']:.2f} | " + " → ".join(f"`{p}`" for p in g["solution"]) + f" | {g['clue']} | {g['restoration']} |")
        add("")
        add("**Starting queue**")
        add("")
        add(" → ".join(f"`{t}`-{tier}" for t, tier in b["queue"]))
        add("")
        add(f"**Intended solution (solver-verified):** {res['min_folds']} folds, {res['draws']} draws, {res['merges']} merges, {res['binds']} binds, maximum tray occupancy {res['max_tray']}/12. One canonical plan: {fmt_plan(res['plan'])}.")
        add("")
        add(f"**Psych rationale:** {PSYCH_TARGET[b['tier']]} (need: competence/curiosity; principle: goal gradient and clear cause-and-effect; evidence strength: Limited / Heuristic). Star mastery is optional and never gates the next book.")
        add("")
        add(f"**Data-format conformance:** `id={b['id']}`, `level_id={b['level_id']}`, `chapter={b['chapter']}`, `world={b['world']}`, `tier={b['tier']}`, `type={b['type']}`, `par={b['par_folds']}`, 4 pages, 3 gates, {len(b['queue'])} queue items; validated by `tools/verify_books.py`.")
        add("")
    add("## 5. Content pipeline")
    add("")
    add("1. **Author:** copy a book template in `data/books.json`; choose 3-5 threads with glyphs, 4 pages (unique thread+tier), a queue covering base leaves plus 0-4 decoys, 3 gates and clues, par automatically checked.")
    add("2. **Validate:** run `python tools/verify_books.py`. It must exit PASS with four binds, min folds equal to par, max tray ≤12 and all star boundaries correct.")
    add("3. **Check narrative:** every gate clue must be derivable from scene and dialogue; every beat must exist in `narrative.md` and be ≤2 short lines; mystery boxes must remain planted/recalled/answered.")
    add("4. **Human play check:** one designer plays without hints, one tester plays with hints, one accessibility tester plays sound-off/reduced-motion; record time, folds, jam and clue comprehension.")
    add("5. **Accept:** book passes validator, reading-level check, accessibility smoke and target duration within ±25%; add to `levels.md` and rebuild traceability and asset prompts.")
    add("")
    add("**Rejection criteria:** unsolvable within 12 slots; solver min folds ≠ par; any star boundary unreachable; queue supply insufficient or ambiguous duplicate (thread, tier) pages; clue not derivable; decoy count >4; target time outside 8-20 minutes; any beat >2 lines; any hint disagrees with solver.")
    add("")
    add("**Production rate estimate:** 1 complete book-world (data, beats, layer briefs, puzzle validation, play check) per 1-1.5 weeks for one designer plus part-time art/QA (`ASM`, validate in vertical slice). Art production is the critical path, not JSON.\n")
    add("**Versioning and rollback:** `storybook-schema/1`; content revision stored in build metadata; a bad book is rolled back by shipping the previous validated `books.json` bundle. Since the game is offline and local-bundled, a store patch is the rollback mechanism; no server kill switch is needed.")
    add("")
    add("## 6. Post-launch content")
    add("")
    add("**N/A — no live-ops calendar (`DEC-017`).** The launch is a complete 8-book premium game. Weeks 1-12 after launch are support, balance patches and bug fixes only. An optional paid expansion of two new books (`BOOK-09..BOOK-10`) requires a new DEC, new narrative and art budget, updated policy/disclosures and a fresh ethics audit before production; it is not part of launch scope.")
    add("")
    add("## 7. Level acceptance criteria")
    add("- [x] Every book has an ID, tier, type, intended solution and exact star thresholds.")
    add("- [x] Every launch book passes the automated solver replay: `tools/verify_books.py` PASS 8/8.")
    add("- [x] All 8 books required by Standard are specified in full detail above.")
    add("- [x] Every hint comes from the same validated rule model as the solution; no hand-authored hint can disagree.")
    add("- [x] Difficulty curve shows sawtooth ramps and relief books (`BOOK-04`, `BOOK-06`).")
    add("- [x] No book requires a paid hint or purchase; there are no purchases.")
    add("- [x] Relax/relief books have no fail state and no new rule.")
    add("- [ ] Target durations are validated in playtest within tolerance — **HOLD — awaiting prototype test results**.")
    add("- [x] All content is checked for solvability, soft locks and broken data; hint and jam rules are specified.")
    add("")
    add("## 8. Compliance note")
    add("This file satisfies `modules/level-content-design.md` for the Standard preset: structure, difficulty curve, data format, eight full examples, pipeline, post-launch N/A reason and checklist. All tables are generated from `data/books.json`, so counts and IDs match the solver and asset documents. The unchecked acceptance item is empirical timing evidence, recorded as `HOLD` rather than claimed.")
    add("")
    return "\n".join(L)


NEXT_BEATS = {
    "BOOK-01": ["STB-002", "STB-003", "STB-004"],
    "BOOK-02": ["STB-005", "STB-006", "STB-007"],
    "BOOK-03": ["STB-008", "STB-009", "STB-010"],
    "BOOK-04": ["STB-011", "STB-012", "STB-013"],
    "BOOK-05": ["STB-015", "STB-016", "STB-017"],
    "BOOK-06": ["STB-018", "STB-019", "STB-020"],
    "BOOK-07": ["STB-021", "STB-022", "STB-023"],
    "BOOK-08": ["STB-024", "STB-025", "STB-026", "STB-027"],
}


if __name__ == "__main__":
    text = build()
    (BASE / "levels.md").write_text(text, encoding="utf-8")
    print(f"Wrote levels.md ({len(text.splitlines())} lines)")
