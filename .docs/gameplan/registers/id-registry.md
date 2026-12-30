# ID Registry

Every ID family in the package, its owning file, count and status. Individual IDs of data families are listed in the owning JSON/CSV; register IDs are listed row-by-row in their registers. Status values: `Specified` (designed and cross-referenced), `Tested (data)` (validated by a deterministic tool in this repo), `Tested (sim)` (validated by the economy simulator), `Planned` (reserved only; none used), `Blocked` (none).

| ID family | IDs / range | Count | Owning file | Status | Notes |
|---|---|---|---|---|---|
| Requirements | `REQ-001..REQ-032` | 32 | `registers/requirements.md` | Specified | Atomic P0-P3 requirements with acceptance and tests |
| Assumptions | `ASM-001..ASM-022` | 22 | `registers/assumptions.md` | Specified | All open except those confirmed by DEC; every one has validation plan |
| Decisions | `DEC-001..DEC-022` | 22 | `registers/decision-log.md` | Specified | Includes org-target evidence DEC-022 |
| Open questions | `OQ-001..OQ-015` | 15 | `registers/open-questions.md` | Specified | Owners and needed-by milestones set |
| Risks | `RSK-001..RSK-015` | 15 | `registers/risk-register.md` | Specified | Active risks with early warning and mitigation |
| Policy rows | `POL-001..POL-014` | 14 | `registers/policy-register.md` | Specified | Checked 2026-12-30; next review 2027-03-30 |
| Ethics audit | `ETH-001..ETH-034` | 34 | `ethics-audit.md` | Specified | 34 PASS / 0 FIX; covers EQ-01..EQ-21 |
| Tests | `TC-UI-001..TC-LOC-003` (16 areas) | 100 | `test-notes.md` | Specified | 0 executed; execution HOLD until build |
| Reward rows | `DM-001..DM-025` | 25 | `reward-map.md` | Specified | Every row has level, timing, need, reduced-motion and colour step |
| Screens/popups | `SCR-BOOT-01..SCR-SYS-05` | 21 | `screens-and-ui.md` | Specified | IDs: SCR-BIND-01, SCR-BIND-02, SCR-BIND-03, SCR-BOOT-01, SCR-HUB-01, SCR-HUB-02, SCR-HUB-03, SCR-HUB-04, SCR-MENU-01, SCR-RESULT-01, SCR-RESULT-02, SCR-SYS-01, SCR-SYS-02, SCR-SYS-03, SCR-SYS-04, SCR-SYS-05, SCR-WORLD-01, SCR-WORLD-02, SCR-WORLD-03, SCR-WORLD-04, SCR-WORLD-05 |
| Chapters | `CH-01..CH-04` | 4 | `data/books.json`, `narrative.md` | Tested (data) | 4 chapters × 2 books |
| Books / levels | `BOOK-01..BOOK-08` / `LVL-01-01..LVL-04-02` | 8 | `data/books.json`, `levels.md` | Tested (data) | 8 books, 8 levels |
| Worlds | `WLD-01..WLD-08` | 8 | `data/books.json`, `art-assets.md` | Specified | One distinct 4-layer world per book |
| Story pages | `PAGE-01-A..PAGE-08-D` | 32 | `data/books.json` | Tested (data) | 8 books × 4 pages, unique thread+tier |
| Story Weave gates | `WEAVE-01-A..WEAVE-08-C` | 24 | `data/books.json` | Tested (data) | 8 books × 3 gates |
| Story beats | `STB-001..STB-028` | 28 | `narrative.md` | Specified | 28 delivery rows, 2 lines max; STB-027 is the required authored choice |
| Endings | `ENDING-01..ENDING-03` | 3 | `narrative.md` §4.1 | Specified | Equal-outcome prewritten last lines |
| Mechanics | `MECH-001..MECH-006` | 6 | `mechanics.md` §9 | Specified | Each has Psych Rationale and mastery arc |
| Controls | `CTRL-01..CTRL-17` | 17 | `mechanics.md` §2 | Specified | Touch, mouse/keyboard, gamepad intent mapping |
| Objects | `OBJ-001..OBJ-017` | 17 | `mechanics.md` §4 | Specified | Deterministic state objects; `OBJ-001..OBJ-017` overlap namespace with asset names only by prefix area (assets use `AST-OBJ-*`) |
| Tutorial steps | `TUT-001..TUT-012` | 12 | `mechanics.md` §6 | Specified | One idea per step; skippable/replayable |
| Currencies | `CUR-01..CUR-02` | 2 | `economy.md` §1 | Tested (sim) | Lamplight spendable; Keepsake token collectible |
| Economy sources | `SRC-01..SRC-16` | 16 | `economy.md` §2.1 | Tested (sim) | 8 first-clear grants + 8 Keepsake grants |
| Economy sinks | `SNK-01..SNK-09` | 9 | `economy.md` §2.2 | Tested (sim) | 5 rooms + 4 trinkets |
| Rooms | `RMS-01..RMS-05` | 5 | `economy.md` §5 | Tested (sim) | Cosmetic; total cost 20 |
| Shelf trinkets | `TRK-01..TRK-04` | 4 | `economy.md` §5 | Tested (sim) | Cosmetic; 2 each after RMS-05 |
| Keepsakes | `KEEP-01..KEEP-08` | 8 | `economy.md` §2.1 | Specified | One optional note per world |
| Unlock rows | `UNL-01..UNL-15` | 15 | `economy.md` §4 | Specified | Includes expected Day 1/7/30 journey |
| Base visual assets | `AST-UI-001..AST-STORE-010` | 206 | `data/asset-register.csv` | Specified | 60 UI + 11 HUB + 40 WORLD + 12 CHAR + 61 OBJ + 12 VFX + 10 STORE |
| Generated visual outputs | `AST-*` (states expanded) | 248 | `asset-engine.md` Batches 1-4/8 | Specified | 102 UI outputs + 146 single-state visuals |
| Animation IDs | `ANM-SCR-001..ANM-END-005` | 159 | `animation-audio.md` §2 | Specified | 134 procedural + 25 generated sheets |
| Animation sheets | `ANM-CHAR-001-sheet..ANM-CHAR-025-sheet` | 25 | `asset-engine.md` Batch 5 | Specified | 25 generated character sheets |
| SFX bases | `SFX-UI-001..SFX-AMB-004` | 53 | `animation-audio.md` §3 | Specified | 12 UI, 12 BIND, 10 WORLD, 15 CHAR, 4 AMB |
| SFX outputs | `SFX-*-v1..vN` | 132 | `asset-engine.md` Batch 6 | Specified | Every variant has its own prompt |
| Music tracks/stems | `MUS-001..MUS-022` | 22 | `animation-audio.md` §4 | Specified | 8 base world themes + 8 Heart Stems + 6 shared tracks |
| Haptics | `HAP-001..HAP-006` | 6 | `animation-audio.md` §5.1 | Specified | Independent toggle; never sole feedback |
| Source-only assets | `AST-FONT-001..002`, `AST-SHOT-001..006`, `AST-VIDEO-001` | 9 | `asset-engine.md` §10 | Specified | 2 fonts + 6 screenshot plans + 1 video plan |
| Systems | `SYS-INPUT-01..SYS-BUILD-01` | 16 | `technical-plan.md` §2.2 | Specified | Each with responsibility, failure, test hook |
| Prefabs | `PF-UI-01..12`, `PF-GP-01..11`, `PF-FX-01`, `PF-SYS-01..02` | 26 | `screens-and-ui.md` §10 | Specified | Unity prefab plan IDs |
| Layout matrix | `RES-01..RES-05` | 5 | `screens-and-ui.md` §7 | Specified | 1280x720 through 2048x1536 |
| Reuse components | `PB-*`, `UNITY-*`, `BM-*` | 25 | `reuse-register.csv` | Specified | Decisions: REUSE, CONFIGURE, EXTEND, NEW |
| Store launch capture | `AST-STORE-001..010`, `AST-SHOT-001..006`, `AST-VIDEO-001` | 17 | `release-legal.md` §3.2 | Specified | 10 generated art + 6 screenshot captures + 1 trailer |
| File deliverables | `DEL-001..DEL-037` | 37 | `deliverable-manifest.md` | Written / N/A | 32 written + 5 N/A |

## ID rules

- IDs are stable and are never generated from display names. Prefix areas are disjoint: gameplay `OBJ-###` lives in `mechanics.md`; visual objects are `AST-OBJ-###` in the asset register.
- Register rows, data JSON/CSV, prompt pack, tests and traceability are generated from the same `tools/` sources where practical, and `tools/validate_package.py` checks every family's count and cross-references.
- No unresolved placeholder ID exists. Reserved IDs that are not used (for example `FORM-*` in another project) are not present in this package.
- When an ID changes, every owning file, register, prompt row, test and traceability row is updated together, and the change is recorded as a `DEC`.
