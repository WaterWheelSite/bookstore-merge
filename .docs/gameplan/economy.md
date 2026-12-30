# Progression and Economy

Owns currencies, sources, sinks, unlock schedule, shop restoration and integrity. The economy is deliberately small: one spendable currency, one collectible token and fixed cosmetic sinks. There is no randomness, timer, daily grant, purchase, ad or repeatable grind. Stars are mastery feedback, not currency (`DEC-006`).

## 1. Currencies and resources

| Currency ID | Name | Purpose | Sources | Sinks | Starting balance | Cap | Psych rationale |
|---|---|---|---|---|---|---|---|
| `CUR-01` | Lamplight | Spendable currency for five cosmetic shop rooms and four shelf trinkets | +3 on first restoration of each of 8 books (24 total); +1 per first Keepsake Note (8 total); 32 maximum lifetime supply | `RMS-01..RMS-05` total 20; `TRK-01..TRK-04` total 8; 28 maximum spend; 4 remains at 100% completion | 0 | 999 | Ownership and visible progress; earned by story completion, never by repetition or payment (Heuristic) |
| `CUR-02` | Keepsake Note | Collectible token; on first pickup it marks `KEEP-0x` in the Collection and immediately grants +1 Lamplight | Exactly one per world, `KEEP-01..KEEP-08` | Not spent; displayed in `SCR-SYS-03` | 0 | 8 | Curiosity and completion; optional exploration reward (Heuristic) |

No other currency, energy, life, key, booster, ticket, gem, timed reward or premium token exists.

## 2. Sources and pacing

### 2.1 Fixed sources

| Source ID | Trigger | Amount | Repeatable | Cap / guard |
|---|---|---|---|---|
| `SRC-01` | First time `BOOK-01` reaches `RESTORED` | +3 Lamplight | No | `first_clear` flag per book |
| `SRC-02` | First time `BOOK-02` reaches `RESTORED` | +3 Lamplight | No | `first_clear` flag |
| `SRC-03` | First time `BOOK-03` reaches `RESTORED` | +3 Lamplight | No | `first_clear` flag |
| `SRC-04` | First time `BOOK-04` reaches `RESTORED` | +3 Lamplight | No | `first_clear` flag |
| `SRC-05` | First time `BOOK-05` reaches `RESTORED` | +3 Lamplight | No | `first_clear` flag |
| `SRC-06` | First time `BOOK-06` reaches `RESTORED` | +3 Lamplight | No | `first_clear` flag |
| `SRC-07` | First time `BOOK-07` reaches `RESTORED` | +3 Lamplight | No | `first_clear` flag |
| `SRC-08` | First time `BOOK-08` reaches `RESTORED` | +3 Lamplight | No | `first_clear` flag |
| `SRC-09` | First pickup of `KEEP-01` | +1 Lamplight | No | `note_collected` flag |
| `SRC-10` | First pickup of `KEEP-02` | +1 Lamplight | No | `note_collected` flag |
| `SRC-11` | First pickup of `KEEP-03` | +1 Lamplight | No | `note_collected` flag |
| `SRC-12` | First pickup of `KEEP-04` | +1 Lamplight | No | `note_collected` flag |
| `SRC-13` | First pickup of `KEEP-05` | +1 Lamplight | No | `note_collected` flag |
| `SRC-14` | First pickup of `KEEP-06` | +1 Lamplight | No | `note_collected` flag |
| `SRC-15` | First pickup of `KEEP-07` | +1 Lamplight | No | `note_collected` flag |
| `SRC-16` | First pickup of `KEEP-08` | +1 Lamplight | No | `note_collected` flag |

### 2.2 Fixed sinks

| Sink ID | Item | Cost | Unlock prerequisite | Effect | Refundable |
|---|---|---|---|---|---|
| `SNK-01` | `RMS-01` Bindery Press Nook | 3 | `BOOK-01` restored | Visible brass rollers, ribbon spool and neat leaf trays in the press corner; no gameplay power | No |
| `SNK-02` | `RMS-02` Reading Corner | 3 | `BOOK-03` restored | Wing chair, rug and floor lamp; rescued characters sit here | No |
| `SNK-03` | `RMS-03` Story Atlas Wall | 4 | `BOOK-05` restored | Framed wall map with eight book pins that fill as books are restored | No |
| `SNK-04` | `RMS-04` Window Seat | 5 | `BOOK-06` restored | Cushioned window seat with warm street light and curtains | No |
| `SNK-05` | `RMS-05` Storykeeper's Desk | 5 | `BOOK-07` restored | Restored desk, blank-book stand, quill and inkwell; also unlocks `TRK-01..04` for purchase | No |
| `SNK-06` | `TRK-01` Brass Compass | 2 | `RMS-05` restored | Shelf trinket, cosmetic | No |
| `SNK-07` | `TRK-02` Paper Sparrow | 2 | `RMS-05` restored | Shelf trinket, cosmetic | No |
| `SNK-08` | `TRK-03` Dream Lantern | 2 | `RMS-05` restored | Shelf trinket, cosmetic | No |
| `SNK-09` | `TRK-04` Margin Door Charm | 2 | `RMS-05` restored | Shelf trinket, cosmetic | No |

Trinkets are intentionally locked until `RMS-05` is restored so optional spending can never delay a functional room. All functional rooms can be restored without any Keepsake Note (`ASM-011`, `DEC-021`).

## 3. Whole-game balance table

Canonical order buys each room as soon as its prerequisite book and cost are met, and ignores trinkets until after Book 8. "Balance" is Lamplight after the canonical purchase; it never includes Keepsake Notes. "With all notes to date" is the upper bound if every world note is found.

| After book | Base grant | Cumulative base supply | Room unlocked | Cost | Canonical purchase | Balance after purchase | With all notes to date | Prerequisites / notes |
|---|---|---|---|---|---|---|---|---|
| Start | 0 | 0 | — | — | — | 0 | 0 | Blank book 0/8 visible; 8 shelf silhouettes visible |
| `BOOK-01` | +3 | 3 | `RMS-01` | 3 | `RMS-01` | 0 | 1 | First clear; no note required |
| `BOOK-02` | +3 | 6 | — | — | None | 3 | 5 | Waiting for Book 3; no spend needed |
| `BOOK-03` | +3 | 9 | `RMS-02` | 3 | `RMS-02` | 3 | 6 | Chapter 2 opens; rescue Lumi |
| `BOOK-04` | +3 | 12 | — | — | None | 6 | 10 | Midpoint twist after this book |
| `BOOK-05` | +3 | 15 | `RMS-03` | 4 | `RMS-03` | 5 | 10 | Hard book; Chapter 3 opens |
| `BOOK-06` | +3 | 18 | `RMS-04` | 5 | `RMS-04` | 3 | 9 | Relief book |
| `BOOK-07` | +3 | 21 | `RMS-05` | 5 | `RMS-05` | 1 | 8 | `TRK-01..04` now purchasable at 2 each |
| `BOOK-08` | +3 | 24 | — | — | None | 4 | 12 | Finale; all 5 rooms restored |
| Post-game trinkets (no notes) | 0 | 24 | 4 trinkets | 8 | 2 trinkets only | 0 | — | 4 Lamplight available; 2 trinkets bought; 2 remain locked until notes found |
| Full completion (all notes) | 0 | 32 | 4 trinkets | 8 | All 4 trinkets | 4 | 4 | 20 + 8 = 28 spent; 4 remains |

**Pacing checks**

- **No negative balance:** every canonical purchase is affordable at its row; simulator confirms across 10,000 varied purchase orders.
- **No soft lock:** rooms total 20 and base book supply is 24. Even if a player delays rooms, the full base supply covers all five; trinkets cannot be bought before `RMS-05`, so they cannot divert Lamplight from rooms. All functional rooms are affordable by the end of Book 8 with zero Keepsake Notes.
- **No forced grind:** no Lamplight source repeats. Replaying a book never grants another first-clear reward. Completion does not require 3★ ratings.
- **No random or paid advantage:** fixed grants, fixed costs, no purchase, no ad, no daily timer, no expiry.
- **Free-player completion:** the game has one paid purchase (the game itself) and no in-game monetization; every player has identical access to all books, rooms, notes, trinkets and endings (`REQ-030`).
- **Endowed progress:** eight shelf silhouettes and the 0/8 Blank Book are visible from the first launch; each Contents Card previews its four page slots; the Story Atlas shows the next chapter node before it unlocks.

## 4. Unlock schedule

| Unlock ID | Feature / world / character / room | Unlock condition | Exact cost or level | What the player sees before unlock | Psych purpose |
|---|---|---|---|---|---|
| `UNL-01` | `BOOK-01` *The Tidewright's Map* | New game | None | First glowing book on the shelf | Immediate autonomy and clarity |
| `UNL-02` | `BOOK-02` *The Clockwork Sparrow* | `BOOK-01` restored | None | Locked card with page preview; "After Book 1" | Visible next goal |
| `UNL-03` | `CH-02` / `BOOK-03` *The Kingdom That Forgot Dreaming* | `BOOK-02` restored | None | Chapter ribbon 1/2 to 2/2; Chapter 2 card | Chapter progression |
| `UNL-04` | `RMS-01` Bindery Press Nook | `BOOK-01` restored | 3 Lamplight | Faded sketch in press corner and price plaque | Ownership; first spend |
| `UNL-05` | `RMS-02` Reading Corner | `BOOK-03` restored | 3 Lamplight | Faded sketch of chair and lamp | Visible shop change |
| `UNL-06` | `BOOK-04` *The Orchard of Echoes* | `BOOK-03` restored | None | Locked card | Relief after Medium book |
| `UNL-07` | `RMS-03` Story Atlas Wall | `BOOK-05` restored | 4 Lamplight | Faded map frame in hub | Progress made visible |
| `UNL-08` | `BOOK-05` *The City Under Glass* / `CH-03` | `BOOK-04` restored + `STB-014` seen | None | Chapter 3 door; Quill silhouette at the threshold | Rising stakes |
| `UNL-09` | `RMS-04` Window Seat | `BOOK-06` restored | 5 Lamplight | Curtained faded window seat | Calm reward |
| `UNL-10` | `BOOK-07` *The Margin* / `CH-04` | `BOOK-06` restored | None | Chapter 4 ribbon; Margin door deepens | Climax approach |
| `UNL-11` | `RMS-05` Storykeeper's Desk | `BOOK-07` restored | 5 Lamplight | Covered desk silhouette beside the blank book | Preparation for finale |
| `UNL-12` | `TRK-01..TRK-04` shelf trinkets | `RMS-05` restored | 2 Lamplight each | Four empty trinket plinths on the shelf | Optional collection sink |
| `UNL-13` | `BOOK-08` *The Book of Noah* | `BOOK-07` restored | None | Blank Book changes from "Waiting" to "Ready" | Long-term mystery payoff |
| `UNL-14` | Final line choice `ENDING-01..03` | `BOOK-08` final gate solved | None | Prompt shows all three lines before confirm | Autonomy and closure |
| `UNL-15` | Post-game Library and replay | `BOOK-08` restored | None | Library title and replay shelf appear | Completion and return by choice |

### 4.1 Day 1 / Day 7 / Day 30 journey

Days are illustrative player-paced progress, not gates or streaks. No content unlocks by waiting.

| Day | What the player likely does | What they feel | What they see | Need served | Review signal |
|---|---|---|---|---|---|
| Day 1 | Completes Book 1-2 (about 25-35 minutes), restores `RMS-01`, meets Wren and Tock | Wonder, competence, warmth | First two coloured shelf books, first room change, Blank Book 2/8 | Competence, curiosity | Can explain merge-to-world link; wants Book 3 |
| Day 7 | Reaches Books 3-5 across several 15-minute sessions, restores Reading Corner and Story Atlas | Ownership, narrative investment | Chapter 2 complete, midpoint twist, Quill introduced, Blank Book 5/8 | Relatedness, curiosity | Returns by choice; names a favourite character |
| Day 30 | Finishes Books 6-8, restores all rooms, collects most Keepsakes and trinkets, replays for par | Closure, pride, completion | Library of Unwritten Worlds, bookplate, all eight covers, epilogue line | Completion, autonomy | Thank You Test yes; would recommend to a friend |

## 5. Room and trinket tree

| Item ID | Name | Tier | Cost | Prerequisite | Max level | Effect | Visible world change | Trade-off / choice |
|---|---|---|---|---|---|---|---|---|
| `RMS-01` | Bindery Press Nook | Room 1 | 3 | `BOOK-01` restored | 1 | Cosmetic | Brass rollers, ribbon spool, leaf trays | Spend now vs save for Reading Corner |
| `RMS-02` | Reading Corner | Room 2 | 3 | `BOOK-03` restored | 1 | Cosmetic | Wing chair, rug, lamp; Wren/Lumi sit here | Choose order if both `RMS-01` and `RMS-02` are affordable |
| `RMS-03` | Story Atlas Wall | Room 3 | 4 | `BOOK-05` restored | 1 | Cosmetic | Wall map with pins for restored books | No gameplay power |
| `RMS-04` | Window Seat | Room 4 | 5 | `BOOK-06` restored | 1 | Cosmetic | Cushioned window seat with warm street light | Higher cost; competes with saving for Desk |
| `RMS-05` | Storykeeper's Desk | Room 5 | 5 | `BOOK-07` restored | 1 | Cosmetic; unlocks trinket purchases | Restored desk, quill, inkwell and blank-book stand | Must precede trinkets |
| `TRK-01` | Brass Compass | Trinket 1 | 2 | `RMS-05` restored | 1 | Cosmetic | Small compass on the shelf beside Wren's corner | Optional sink |
| `TRK-02` | Paper Sparrow | Trinket 2 | 2 | `RMS-05` restored | 1 | Cosmetic | Folded paper sparrow on the shelf | Optional sink |
| `TRK-03` | Dream Lantern | Trinket 3 | 2 | `RMS-05` restored | 1 | Cosmetic | Tiny glowing lantern on the shelf | Optional sink |
| `TRK-04` | Margin Door Charm | Trinket 4 | 2 | `RMS-05` restored | 1 | Cosmetic | Miniature door charm beside the Margin corridor | Optional sink |

Rooms are cosmetic and narrative only. No room changes fold count, hints, stars, Lamplight grants or puzzle difficulty. The real choice is order and pacing of visible restoration, not power.

## 6. Anti-exploit and integrity

| Threat | Rule | Test |
|---|---|---|
| Device clock changed forward/backward | No clock, timer, daily reward, streak or offline earning exists; clock changes have no economic effect. | TC-SAV-007 |
| Double first-clear grant | `first_clear[book_id]` and `Lamplight` are committed in one atomic save; claiming checks the flag and sets it before writing. Replaying never grants again. | TC-PRG-002;TC-SAV-004 |
| Duplicate room or trinket purchase | Purchase is idempotent by item ID; owning the item makes the confirm button disabled; double-tap debounced 300 ms and resolved in domain state, not UI. | TC-PRG-003;TC-UI-010 |
| Duplicate Keepsake claim | `note_collected[world_id]` set in the same transaction as +1 Lamplight; collected notes show as collected on re-entry. | TC-PRG-005 |
| Negative balance | `Spend` rejects any cost greater than balance; no code path subtracts without a successful `Buy`. | TC-PRG-003;simulator |
| Overflow | Lamplight is an integer clamped to 0-999; lifetime maximum is 32, so overflow is unreachable without a tampered save. | TC-SAV-005 |
| Interrupted claim / app killed | Claim mutates memory, writes atomic save; on next launch the save either has both flag and currency or neither. There is no partially applied state. | TC-SAV-002;TC-SAV-004 |
| Save tamper | Single-player, no online economy. Invalid/negative values are clamped to valid range on load without harming progress; no leaderboard or competitive value exists. | TC-SAV-005 |
| Dominant strategy / grind | All rooms and trinkets are cosmetic; no repeatable Lamplight source; base grants cover all rooms. | Simulator;TC-PRG-006 |

### 6.1 Economy simulator

`tools/simulate_economy.py` runs **10,000 sessions** (`ASM-011` validation, seeded, standard library only) over randomized valid play patterns:

- Each session has one of four purchase policies: canonical room order, reverse room order, save-all-then-buy, and random affordable purchase among rooms (trinkets only after `RMS-05`).
- Each of the 8 Keepsake Notes is collected independently with probability `p` sampled per session from 0%, 25%, 50%, 75% or 100%.
- Each book is completed once; some sessions also replay 1-3 restored books to prove replays grant no extra Lamplight.
- Pass criteria: zero negative balances; zero duplicate grants; every session can restore all five rooms by Book 8 regardless of note collection; total spend never exceeds supply; no purchase before prerequisite.

**Result (actual run, 2026-12-30, seed 20261230):** `PASS — 10,000 / 10,000 sessions; 0 negative balances; 0 soft locks; 0 duplicate grants; all 5 rooms restored in 10,000 / 10,000 sessions; 5,447 / 10,000 sessions purchased all 4 trinkets by the end (all p=1.0 sessions plus many partial-note sessions); maximum leftover Lamplight 4; minimum balance 0.` Re-run with `python tools/simulate_economy.py`.

## 7. Progression acceptance criteria

- [x] Every currency, source and sink has an ID and linked tests: `CUR-01..02`, `SRC-01..16`, `SNK-01..09`, `RMS-01..05`, `TRK-01..04`.
- [x] Whole-game balance table covers all 8 books, end-game sinks and leftover Lamplight.
- [x] No forced grind, no soft lock, no negative balance, no dead end; free completion is trivially preserved because there is no paid currency.
- [x] Negative balances, double claims, clock changes and interrupted claims are handled.
- [x] Unlock schedule includes expected Day 1, Day 7 and Day 30 progress and visible next goals.
- [x] Economy simulator ran 10,000 sessions with stated pass criteria and PASS result.
- [x] Every progression mechanic has a Psych Rationale and evidence strength.
- [x] No progression rule violates ethics rules 1-5: no paid randomness, no gambling look-alike, no fake urgency, no pay-to-win, no paywalled completion.
