#!/usr/bin/env python3
"""Generate registers/id-registry.md from owner files and spec data."""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / ".docs" / "gameplan"
sys.path.insert(0, str(HERE))
import spec_data as S  # noqa: E402
import build_test_notes as BT  # noqa: E402


def read(rel: str) -> str:
    return (BASE / rel).read_text(encoding="utf-8")


def count_ids(rel: str, prefix: str, width: int) -> int:
    t = read(rel)
    return len(re.findall(rf"^`?\|? ?{re.escape(prefix)}-(\d{{{width}}})`?", t, re.M)) if False else len(set(re.findall(rf"{re.escape(prefix)}-(\d{{{width}}})", t)))


def markdown_rows(rel: str, prefixes: list[str]) -> int:
    t = read(rel)
    total = 0
    for line in t.splitlines():
        if any(re.match(rf"^\| `?{re.escape(p)}-", line) for p in prefixes):
            total += 1
    return total


BOOKS = json.loads(read("data/books.json"))
book_books = BOOKS["books"]
counts = json.loads(read("data/spec.json"))["counts"]
req_n = markdown_rows("registers/requirements.md", ["REQ"])
asm_n = markdown_rows("registers/assumptions.md", ["ASM"])
dec_n = markdown_rows("registers/decision-log.md", ["DEC"])
oq_n = markdown_rows("registers/open-questions.md", ["OQ"])
rsk_n = markdown_rows("registers/risk-register.md", ["RSK"])
pol_n = markdown_rows("registers/policy-register.md", ["POL"])
eth_n = markdown_rows("ethics-audit.md", ["ETH"])
dm_n = markdown_rows("reward-map.md", ["DM"])
tc_n = len(BT.CASES)
scr_ids = set(re.findall(r"SCR-[A-Z]+-\d{2}", read("screens-and-ui.md")))
reuse_rows = list(csv.DictReader((BASE / "reuse-register.csv").open(encoding="utf-8", newline="")))

L: list[str] = []
add = L.append
add("# ID Registry")
add("")
add("Every ID family in the package, its owning file, count and status. Individual IDs of data families are listed in the owning JSON/CSV; register IDs are listed row-by-row in their registers. Status values: `Specified` (designed and cross-referenced), `Tested (data)` (validated by a deterministic tool in this repo), `Tested (sim)` (validated by the economy simulator), `Planned` (reserved only; none used), `Blocked` (none).")
add("")
add("| ID family | IDs / range | Count | Owning file | Status | Notes |")
add("|---|---|---|---|---|---|")
add(f"| Requirements | `REQ-001..REQ-{req_n:03d}` | {req_n} | `registers/requirements.md` | Specified | Atomic P0-P3 requirements with acceptance and tests |")
add(f"| Assumptions | `ASM-001..ASM-{asm_n:03d}` | {asm_n} | `registers/assumptions.md` | Specified | All open except those confirmed by DEC; every one has validation plan |")
add(f"| Decisions | `DEC-001..DEC-{dec_n:03d}` | {dec_n} | `registers/decision-log.md` | Specified | Includes org-target evidence DEC-022 |")
add(f"| Open questions | `OQ-001..OQ-{oq_n:03d}` | {oq_n} | `registers/open-questions.md` | Specified | Owners and needed-by milestones set |")
add(f"| Risks | `RSK-001..RSK-{rsk_n:03d}` | {rsk_n} | `registers/risk-register.md` | Specified | Active risks with early warning and mitigation |")
add(f"| Policy rows | `POL-001..POL-{pol_n:03d}` | {pol_n} | `registers/policy-register.md` | Specified | Checked 2026-12-30; next review 2027-03-30 |")
add(f"| Ethics audit | `ETH-001..ETH-{eth_n:03d}` | {eth_n} | `ethics-audit.md` | Specified | 34 PASS / 0 FIX; covers EQ-01..EQ-21 |")
add(f"| Tests | `TC-UI-001..TC-LOC-003` (16 areas) | {tc_n} | `test-notes.md` | Specified | 0 executed; execution HOLD until build |")
add(f"| Reward rows | `DM-001..DM-{dm_n:03d}` | {dm_n} | `reward-map.md` | Specified | Every row has level, timing, need, reduced-motion and colour step |")
add(f"| Screens/popups | `SCR-BOOT-01..SCR-SYS-05` | {len(scr_ids)} | `screens-and-ui.md` | Specified | IDs: " + ", ".join(sorted(scr_ids)) + " |")
add(f"| Chapters | `CH-01..CH-{len(BOOKS['chapters']):02d}` | {len(BOOKS['chapters'])} | `data/books.json`, `narrative.md` | Tested (data) | 4 chapters × 2 books |")
add(f"| Books / levels | `BOOK-01..BOOK-08` / `LVL-01-01..LVL-04-02` | {len(book_books)} | `data/books.json`, `levels.md` | Tested (data) | 8 books, 8 levels |")
add(f"| Worlds | `WLD-01..WLD-08` | 8 | `data/books.json`, `art-assets.md` | Specified | One distinct 4-layer world per book |")
add(f"| Story pages | `PAGE-01-A..PAGE-08-D` | {sum(len(b['pages']) for b in book_books)} | `data/books.json` | Tested (data) | 8 books × 4 pages, unique thread+tier |")
add(f"| Story Weave gates | `WEAVE-01-A..WEAVE-08-C` | {sum(len(b['weave_gates']) for b in book_books)} | `data/books.json` | Tested (data) | 8 books × 3 gates |")
add("| Story beats | `STB-001..STB-028` | 28 | `narrative.md` | Specified | 28 delivery rows, 2 lines max; STB-027 is the required authored choice |")
add("| Endings | `ENDING-01..ENDING-03` | 3 | `narrative.md` §4.1 | Specified | Equal-outcome prewritten last lines |")
add("| Mechanics | `MECH-001..MECH-006` | 6 | `mechanics.md` §9 | Specified | Each has Psych Rationale and mastery arc |")
add("| Controls | `CTRL-01..CTRL-17` | 17 | `mechanics.md` §2 | Specified | Touch, mouse/keyboard, gamepad intent mapping |")
add("| Objects | `OBJ-001..OBJ-017` | 17 | `mechanics.md` §4 | Specified | Deterministic state objects; `OBJ-001..OBJ-017` overlap namespace with asset names only by prefix area (assets use `AST-OBJ-*`) |")
add("| Tutorial steps | `TUT-001..TUT-012` | 12 | `mechanics.md` §6 | Specified | One idea per step; skippable/replayable |")
add("| Currencies | `CUR-01..CUR-02` | 2 | `economy.md` §1 | Tested (sim) | Lamplight spendable; Keepsake token collectible |")
add("| Economy sources | `SRC-01..SRC-16` | 16 | `economy.md` §2.1 | Tested (sim) | 8 first-clear grants + 8 Keepsake grants |")
add("| Economy sinks | `SNK-01..SNK-09` | 9 | `economy.md` §2.2 | Tested (sim) | 5 rooms + 4 trinkets |")
add("| Rooms | `RMS-01..RMS-05` | 5 | `economy.md` §5 | Tested (sim) | Cosmetic; total cost 20 |")
add("| Shelf trinkets | `TRK-01..TRK-04` | 4 | `economy.md` §5 | Tested (sim) | Cosmetic; 2 each after RMS-05 |")
add("| Keepsakes | `KEEP-01..KEEP-08` | 8 | `economy.md` §2.1 | Specified | One optional note per world |")
add("| Unlock rows | `UNL-01..UNL-15` | 15 | `economy.md` §4 | Specified | Includes expected Day 1/7/30 journey |")
add(f"| Base visual assets | `AST-UI-001..AST-STORE-010` | {counts['assets']} | `data/asset-register.csv` | Specified | 60 UI + 11 HUB + 40 WORLD + 12 CHAR + 61 OBJ + 12 VFX + 10 STORE |")
add(f"| Generated visual outputs | `AST-*` (states expanded) | {counts['generated_visual']} | `asset-engine.md` Batches 1-4/8 | Specified | 102 UI outputs + 146 single-state visuals |")
add(f"| Animation IDs | `ANM-SCR-001..ANM-END-005` | {counts['anims_total']} | `animation-audio.md` §2 | Specified | {counts['procedural_anims']} procedural + {counts['anim_sheets']} generated sheets |")
add(f"| Animation sheets | `ANM-CHAR-001-sheet..ANM-CHAR-025-sheet` | {counts['anim_sheets']} | `asset-engine.md` Batch 5 | Specified | 25 generated character sheets |")
add(f"| SFX bases | `SFX-UI-001..SFX-AMB-004` | {counts['sfx_bases']} | `animation-audio.md` §3 | Specified | 12 UI, 12 BIND, 10 WORLD, 15 CHAR, 4 AMB |")
add(f"| SFX outputs | `SFX-*-v1..vN` | {counts['sfx_outputs']} | `asset-engine.md` Batch 6 | Specified | Every variant has its own prompt |")
add(f"| Music tracks/stems | `MUS-001..MUS-022` | {counts['music']} | `animation-audio.md` §4 | Specified | 8 base world themes + 8 Heart Stems + 6 shared tracks |")
add(f"| Haptics | `HAP-001..HAP-006` | {counts['haptics']} | `animation-audio.md` §5.1 | Specified | Independent toggle; never sole feedback |")
add(f"| Source-only assets | `AST-FONT-001..002`, `AST-SHOT-001..006`, `AST-VIDEO-001` | {counts['source_only']} | `asset-engine.md` §10 | Specified | 2 fonts + 6 screenshot plans + 1 video plan |")
add("| Systems | `SYS-INPUT-01..SYS-BUILD-01` | 16 | `technical-plan.md` §2.2 | Specified | Each with responsibility, failure, test hook |")
add("| Prefabs | `PF-UI-01..12`, `PF-GP-01..11`, `PF-FX-01`, `PF-SYS-01..02` | 26 | `screens-and-ui.md` §10 | Specified | Unity prefab plan IDs |")
add("| Layout matrix | `RES-01..RES-05` | 5 | `screens-and-ui.md` §7 | Specified | 1280x720 through 2048x1536 |")
add(f"| Reuse components | `PB-*`, `UNITY-*`, `BM-*` | {len(reuse_rows)} | `reuse-register.csv` | Specified | Decisions: REUSE, CONFIGURE, EXTEND, NEW |")
add("| Store launch capture | `AST-STORE-001..010`, `AST-SHOT-001..006`, `AST-VIDEO-001` | 17 | `release-legal.md` §3.2 | Specified | 10 generated art + 6 screenshot captures + 1 trailer |")
add("| File deliverables | `DEL-001..DEL-037` | 37 | `deliverable-manifest.md` | Written / N/A | 32 written + 5 N/A |")
add("")
add("## ID rules")
add("")
add("- IDs are stable and are never generated from display names. Prefix areas are disjoint: gameplay `OBJ-###` lives in `mechanics.md`; visual objects are `AST-OBJ-###` in the asset register.")
add("- Register rows, data JSON/CSV, prompt pack, tests and traceability are generated from the same `tools/` sources where practical, and `tools/validate_package.py` checks every family's count and cross-references.")
add("- No unresolved placeholder ID exists. Reserved IDs that are not used (for example `FORM-*` in another project) are not present in this package.")
add("- When an ID changes, every owning file, register, prompt row, test and traceability row is updated together, and the change is recorded as a `DEC`.")
add("")
(BASE / "registers" / "id-registry.md").write_text("\n".join(L), encoding="utf-8")
print(f"Wrote registers/id-registry.md ({len(L)} lines); counts REQ {req_n} ASM {asm_n} DEC {dec_n} OQ {oq_n} RSK {rsk_n} POL {pol_n} ETH {eth_n} DM {dm_n} TC {tc_n} SCR {len(scr_ids)} reuse {len(reuse_rows)}")
