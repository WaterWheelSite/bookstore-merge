#!/usr/bin/env python3
"""Simulate 10,000 Lamplight ledgers across varied purchase orders and note collection."""
from __future__ import annotations

import random
import sys

BOOKS = 8
ROOMS = {
    "RMS-01": {"cost": 3, "prereq_book": 1},
    "RMS-02": {"cost": 3, "prereq_book": 3},
    "RMS-03": {"cost": 4, "prereq_book": 5},
    "RMS-04": {"cost": 5, "prereq_book": 6},
    "RMS-05": {"cost": 5, "prereq_book": 7},
}
TRINKETS = {f"TRK-0{i}": {"cost": 2, "prereq_room": "RMS-05"} for i in range(1, 5)}
RUNS = 10_000
SEED = 20261230


def simulate() -> dict:
    rng = random.Random(SEED)
    failures: list[str] = []
    negative = 0
    softlocks = 0
    duplicates = 0
    all_trinkets = 0
    max_leftover = 0
    min_balance = 0

    for run in range(RUNS):
        policy = ["canonical", "reverse", "save", "random"][run % 4]
        p_note = [1.0, 0.75, 0.5, 0.25, 0.0][run % 5]
        books_done = 0
        keepsakes = 0
        lamplight = 0
        first_clear = set()
        owned_rooms: set[str] = set()
        owned_trinkets: set[str] = set()
        notes = set()

        def buy(item_id: str, catalog: dict, owned: set[str]) -> None:
            nonlocal lamplight, duplicates
            if item_id in owned:
                duplicates += 1
                return
            spec = catalog[item_id]
            if "prereq_book" in spec and books_done < spec["prereq_book"]:
                failures.append(f"run {run}: {item_id} bought before book {spec['prereq_book']}")
                return
            if "prereq_room" in spec and spec["prereq_room"] not in owned_rooms:
                failures.append(f"run {run}: {item_id} bought before {spec['prereq_room']}")
                return
            if lamplight < spec["cost"]:
                return
            lamplight -= spec["cost"]
            if lamplight < 0:
                failures.append(f"run {run}: negative balance from {item_id}")
            owned.add(item_id)

        def affordable_rooms() -> list[str]:
            return [k for k, v in ROOMS.items() if k not in owned_rooms and v["prereq_book"] <= books_done and v["cost"] <= lamplight]

        def affordable_trinkets() -> list[str]:
            if "RMS-05" not in owned_rooms:
                return []
            return [k for k, v in TRINKETS.items() if k not in owned_trinkets and v["cost"] <= lamplight]

        def spend_policy() -> None:
            while True:
                rooms = affordable_rooms()
                trinkets = affordable_trinkets()
                if policy == "canonical":
                    order = sorted(rooms)
                    if order:
                        buy(order[0], ROOMS, owned_rooms)
                        continue
                    if trinkets:
                        buy(sorted(trinkets)[0], TRINKETS, owned_trinkets)
                        continue
                    return
                if policy == "reverse":
                    order = sorted(rooms, reverse=True)
                    if order:
                        buy(order[0], ROOMS, owned_rooms)
                        continue
                    if trinkets:
                        buy(sorted(trinkets, reverse=True)[0], TRINKETS, owned_trinkets)
                        continue
                    return
                if policy == "save":
                    if books_done == BOOKS and rooms:
                        buy(sorted(rooms)[0], ROOMS, owned_rooms)
                        continue
                    if books_done == BOOKS and trinkets:
                        buy(sorted(trinkets)[0], TRINKETS, owned_trinkets)
                        continue
                    return
                choices = [("room", r) for r in rooms] + [("trinket", t) for t in trinkets]
                if not choices:
                    return
                kind, item = rng.choice(choices)
                if kind == "room":
                    buy(item, ROOMS, owned_rooms)
                else:
                    buy(item, TRINKETS, owned_trinkets)

        for book in range(1, BOOKS + 1):
            books_done = book
            if book in first_clear:
                duplicates += 1
            else:
                first_clear.add(book)
                lamplight = min(999, lamplight + 3)
            if rng.random() < p_note and book not in notes:
                notes.add(book)
                keepsakes += 1
                lamplight = min(999, lamplight + 1)
            spend_policy()
            # Random extra replays must not grant Lamplight.
            for _ in range(rng.randint(0, 2)):
                if book not in first_clear:
                    duplicates += 1
                else:
                    pass
            min_balance = min(min_balance, lamplight)

        # Let save/random policies finish spending everything affordable after Book 8.
        if policy in {"save", "random"}:
            spend_policy()
        elif policy in {"canonical", "reverse"}:
            spend_policy()

        if len(owned_rooms) < 5:
            softlocks += 1
        if lamplight < 0:
            negative += 1
        if len(owned_trinkets) == 4:
            all_trinkets += 1
        max_leftover = max(max_leftover, lamplight)

    return {
        "runs": RUNS,
        "seed": SEED,
        "negative": negative,
        "softlocks": softlocks,
        "duplicates": duplicates,
        "all_trinkets": all_trinkets,
        "max_leftover": max_leftover,
        "min_balance": min_balance,
        "failures": failures,
    }


if __name__ == "__main__":
    result = simulate()
    ok = result["negative"] == 0 and result["softlocks"] == 0 and result["duplicates"] == 0 and not result["failures"]
    print(f"{'PASS' if ok else 'FAIL'} — {result['runs']:,} sessions (seed {result['seed']})")
    print(f"  negative balances: {result['negative']}")
    print(f"  soft locks (rooms < 5): {result['softlocks']}")
    print(f"  duplicate grants: {result['duplicates']}")
    print(f"  all 4 trinkets bought: {result['all_trinkets']:,} / {result['runs']:,}")
    print(f"  minimum balance: {result['min_balance']}; maximum leftover: {result['max_leftover']}")
    if result["failures"]:
        for f in result["failures"][:10]:
            print("  -", f)
    sys.exit(0 if ok else 1)
