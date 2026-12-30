# Ethics Audit

Standard-preset full audit. Rules and `EQ-01..EQ-21` questions are owned by `references/ethics.md`; this file records results and evidence, not copies of the rules. Scope: every active mechanic (`MECH-001..006`), every screen group (21 screens), reward and comfort moments (`DM-001..025`), the hint/undo/assist system, monetization/retention/notification N/A decisions and accessibility/privacy provisions.

## 1. Audit result

- **Rows:** 34 (`ETH-001..ETH-034`).
- **Result:** **34 PASS, 0 FIX, 0 open FIX.**
- **Questions covered:** all 21, `EQ-01..EQ-21`.
- **Thank You Test:** recorded in `ETH-011`, `ETH-012`, `ETH-034`; design answer is yes, and the empirical player answer is part of Gate 4 (`HOLD — awaiting prototype test results`).
- **Re-audit trigger:** any change to a mechanic, screen, copy, price, reward, settings, accessibility mode, save behavior, platform target or store disclosure re-runs the affected rows and records the date/owner here.

| Audit ID | Feature (ID) | Question ID | Result | Evidence | Fix owner and date | Re-audit result |
|---|---|---|---|---|---|---|
| `ETH-001` | Merge rule (`MECH-001`) | `EQ-01` | PASS | `mechanics.md` §3.1: merge is deterministic, same thread+tier only, no random outcome, no purchase; `verify_books.py` solves every recipe without chance. | N/A | N/A |
| `ETH-002` | Visual identity (`DEC-018`, `AST-VFX-*`, `reward-map.md` §1) | `EQ-02` | PASS | `art-assets.md` §1 and `screens-and-ui.md` §4: candlelit papercraft, no casino/slot/coin-spend/betting imagery; reward colours are paper/star/ribbon motifs (`AST-VFX-005..010`), no multipliers tied to payment. | N/A | N/A |
| `ETH-003` | Lamplight economy (`CUR-01`, `SRC-01..16`, `SNK-01..09`) | `EQ-01` | PASS | `economy.md` §2: +3 per first book clear and +1 per first Keepsake, fixed; rooms/trinkets cosmetic; no payment, random drop or repeat grind; 10,000-run simulator PASS. | N/A | N/A |
| `ETH-004` | Completion path (`REQ-005`, `REQ-030`, `economy.md` §3) | `EQ-05` | PASS | One-time premium purchase; no in-game currency sold; all 8 books, rooms, trinkets, characters and 3 endings reachable at 1★ without any additional payment; `verify_books.py` confirms every book has a 1★ completion path (hints/free rewind). | N/A | N/A |
| `ETH-005` | Merge and bind mechanics (`MECH-001`, `MECH-002`) | `EQ-16` | PASS | `mechanics.md` §9 Psych Rationale: competence and ownership via visible Contents Card, clear cause and effect, no punishing fail; `profile.md` Player Needs Profile. | N/A | N/A |
| `ETH-006` | Press difficulty and stars (`REQ-006`, `ASM-019`) | `EQ-04` | PASS | `mechanics.md` §3.5: stars never gate books/rooms/finale; unlimited free hints and rewind; par 6-10 folds; no booster or help sold; Books 4 and 6 are relief books (`levels.md` §2). | N/A | N/A |
| `ETH-007` | Near-miss and status copy (`DM-007`, `DM-012`, `DM-024`) | `EQ-09` | PASS | `mechanics.md` §8: "One page left" only when exactly one slot remains; "Not yet" only on real order mismatch; no chance/paid outcome shows near-miss. | N/A | N/A |
| `ETH-008` | Reward previews and delivery (`DM-002..025`, `screens-and-ui.md` §2.15) | `EQ-03` | PASS | Contents Card previews exact pages; Result shows exact star formula and "+3 Lamplight on first clear"; `economy.md` §3 balance table matches implementation spec; no countdown or limited offer exists. | N/A | N/A |
| `ETH-009` | Story, result and epilogue copy (`narrative.md` §4, `STB-028`, `screens-and-ui.md` §2.15-2.16) | `EQ-06` | PASS | All 28 beats reviewed: no guilt, shame, scolding, begging or over-promising; Quill is courteous; Noah's line is welcoming; Result copy is factual ("First clear +3 Lamplight"). | N/A | N/A |
| `ETH-010` | Book Restored stopping point (`SCR-RESULT-01`, `REQ-009`) | `EQ-08` | PASS | `mechanics.md` §3.9-3.12 and `screens-and-ui.md` §2.15: every book ends with a result screen offering Next Book, Return to Shop, Replay, Collection; save committed; no timer or nag. | N/A | N/A |
| `ETH-011` | Book Restored – Thank You Test | `EQ-21` | PASS | Design intent: player made a page that visibly healed a world, gained a warm character thank-you and a clear shop change; summary is factual, no extra spend exists. Empirical check is Gate 4 (`HOLD`). | N/A | Empirical pending in `test-notes.md` |
| `ETH-012` | Whole-game – Thank You Test | `EQ-21` | PASS | `profile.md` Thank You Test sentence; 8-book arc ends with a chosen last line and open library; no purchases, ads or grind to regret; all content complete at launch. Empirical check planned for content round. | N/A | Empirical pending in `test-notes.md` |
| `ETH-013` | Story Weave (`MECH-004`, `REQ-007`) | `EQ-04` | PASS | `mechanics.md` §3.7: clues in scene/dialogue, wrong order consumes nothing, no timer, unlimited hints, no fail state, no difficulty spike sold. | N/A | N/A |
| `ETH-014` | Press Jam and not-yet state (`SCR-BIND-01`, `DM-024`) | `EQ-13` | PASS | `mechanics.md` §3.6, §8: no lose screen; Press Jam primary is free Rewind, secondary Reset, Hint explains; no interstitial or purchase prompt; `screens-and-ui.md` §2.7. | N/A | N/A |
| `ETH-015` | Hints, undo and assist (`REQ-015`, `DM-023`) | `EQ-15` | PASS | `mechanics.md` §7: Hint unlimited and free from solver; Undo unlimited during press; auto-assist pulses after 3 wrong submits or a jam; no paid hint or boost exists. | N/A | N/A |
| `ETH-016` | Gameplay screens (`SCR-BIND-01`, `WORLD-01`, `SCR-WORLD-02`) | `EQ-10` | PASS | `screens-and-ui.md` §2.7, §2.10-2.11 and §3: no purchase entry/prompt, no shop UI, no ad slot; only gameplay/hint/pause controls. | N/A | N/A |
| `ETH-017` | Tutorial (`TUT-001..012`, `SCR-SYS-04`) | `EQ-12` | PASS | `mechanics.md` §6: 12 learn-by-doing steps, skippable from step 2, replayable; no ads or purchase offers; `screens-and-ui.md` §2.20. | N/A | N/A |
| `ETH-018` | Ads, IAP, rewarded continue (`DEC-008`, `DEC-017`) | `EQ-05`, `EQ-11`, `EQ-14` | PASS | N/A features: no ads, no IAP, no rewarded continue/interstitial/banner placement exists in design or manifest (`module-activation.md`; `technical-plan.md` §2.2 absent services); no ad vendor named. | N/A | N/A |
| `ETH-019` | Business model and random rewards | `EQ-01`, `EQ-02` | PASS | `profile.md` and `DEC-008`: premium one-time purchase; no paid randomness, loot boxes, spins, gacha or chance rewards; no gambling look-alike. | N/A | N/A |
| `ETH-020` | Store disclosures and copy (`release-legal.md` §3.3, §5.4) | `EQ-05`, `EQ-15` | PASS | Store copy states "No ads · No in-app purchases · No timers"; long description discloses premium model; no guaranteed retention/revenue/addiction claim; no paid convenience. | N/A | N/A |
| `ETH-021` | Timers, streaks, presence (`module-activation.md` retention N/A, `economy.md` §6) | `EQ-07` | PASS | No daily reward, streak, energy, life or timer exists; no clock-dependent state (`technical-plan.md` §3.1); absence costs nothing and never removes progress. | N/A | N/A |
| `ETH-022` | Notifications | `EQ-17` | PASS | N/A feature: no notification permission, scheduling or copy exists (`technical-plan.md` §2.2; `screens-and-ui.md` §3). | N/A | N/A |
| `ETH-023` | Urgency and scarcity | `EQ-03` | PASS | `release-legal.md` §2.1 cut list and §4: no limited-time offers, countdowns, events, "last chance" or fake scarcity; Book Restored has no timer; exclusive content does not exist. | N/A | N/A |
| `ETH-024` | Child safety and spending pressure (`release-legal.md` §5.3, `REQ-031`) | `EQ-18` | PASS | No purchase, external link, account, UGC, chat, free-text input, social sharing or data collection inside the build; final line is 3 authored options; support contact is outside the app; parent gate N/A with reason. | N/A | N/A |
| `ETH-025` | Diorama walk (`MECH-003`, `SCR-WORLD-01`) | `EQ-16` | PASS | Single-lane walking, no fail/damage/timer, soft marker at 160 px, Scribble point after 20 s idle; serves autonomy, curiosity and relatedness (`mechanics.md` §9). | N/A | N/A |
| `ETH-026` | Ending choice (`MECH-006`, `STB-027`) | `EQ-16` | PASS | Three prewritten last lines shown together; all lead to the same content, rooms and books (`narrative.md` §4.1); supports autonomy without free-text risk. | N/A | N/A |
| `ETH-027` | Ending honesty (`narrative.md` §4.1, `screens-and-ui.md` §2.11) | `EQ-06` | PASS | Choice screen states the line becomes the ending; all options are equal, no "best" ending, no hidden paywall or star gate; epilogue is warm and complete. | N/A | N/A |
| `ETH-028` | Colour and colourblind accessibility (`screens-and-ui.md` §5, `accessibility-localization.md` §1) | `EQ-19` | PASS | Contrast pairs 4.59:1-12.30:1; always-on thread glyph, name and tier notches; colourblind-safe palette toggle; high-contrast mode; `TC-A11Y-001..003`. | N/A | N/A |
| `ETH-029` | Reduced motion and photosensitivity (`animation-audio.md` §2.4-2.5) | `EQ-19` | PASS | Reduced-motion toggle removes shake, zoom, parallax, bounce, confetti and flash; every `ANM-*` row has a replacement; ≤3 flashes/s, no full-screen white flash; `TC-A11Y-004/005`. | N/A | N/A |
| `ETH-030` | Sound-off and haptics (`animation-audio.md` §5, `accessibility-localization.md` §1) | `EQ-19` | PASS | Every critical SFX has a visual/text substitute; full sound-off playthrough `TC-A11Y-006`; independent Haptics toggle; sound-off icon and settings; haptics never sole feedback. | N/A | N/A |
| `ETH-031` | Text, input and semantics (`accessibility-localization.md` §1, `screens-and-ui.md` §7) | `EQ-19` | PASS | 100/125/150% text, 48 dp targets, keyboard/gamepad parity, screen-reader labels and focus order, captions, one-hand primary placement; `TC-A11Y-007..010`. | N/A | N/A |
| `ETH-032` | Consent and privacy (`DEC-008`, `release-legal.md` §5.2) | `EQ-20` | PASS | N/A collection: no ads, analytics, accounts, tracking or third-party SDK; no consent prompt required because no data leaves the device; About screen states no data collection; COPPA/GDPR review planned (`POL-013/014`). | N/A | N/A |
| `ETH-033` | Keepsake collection and optional trinkets (`KEEP-01..08`, `TRK-01..04`) | `EQ-05`, `EQ-16` | PASS | Optional, no fail/FOMO/timer; missing one costs no story, room or ending; trinkets cosmetic; collection screen gives gentle hints, no purchase prompt; `economy.md` §2-3. | N/A | N/A |
| `ETH-034` | Hub, characters and warm tone (`SCR-HUB-01`, `narrative.md` §2-4) | `EQ-21`, `EQ-06` | PASS | Rescued characters thank Noah without guilt or begging; hub changes visibly; Quill's arc ends in reconciliation; no sad-character notification copy anywhere; shop is a calm stopping point. | N/A | N/A |

## 2. Question coverage check

| Question | Covered by |
|---|---|
| `EQ-01` | `ETH-001`, `ETH-003`, `ETH-019` |
| `EQ-02` | `ETH-002`, `ETH-019` |
| `EQ-03` | `ETH-008`, `ETH-023` |
| `EQ-04` | `ETH-006`, `ETH-013` |
| `EQ-05` | `ETH-004`, `ETH-018`, `ETH-020`, `ETH-033` |
| `EQ-06` | `ETH-009`, `ETH-027`, `ETH-034` |
| `EQ-07` | `ETH-021` |
| `EQ-08` | `ETH-010` |
| `EQ-09` | `ETH-007` |
| `EQ-10` | `ETH-016` |
| `EQ-11` | `ETH-018` |
| `EQ-12` | `ETH-017` |
| `EQ-13` | `ETH-014` |
| `EQ-14` | `ETH-018` |
| `EQ-15` | `ETH-015`, `ETH-020` |
| `EQ-16` | `ETH-005`, `ETH-025`, `ETH-026`, `ETH-033` |
| `EQ-17` | `ETH-022` |
| `EQ-18` | `ETH-024` |
| `EQ-19` | `ETH-028`, `ETH-029`, `ETH-030`, `ETH-031` |
| `EQ-20` | `ETH-032` |
| `EQ-21` | `ETH-011`, `ETH-012`, `ETH-034` |

## 3. Thank You Test statement

**Design-level answer: yes.** A session ends with a book restored, a world visibly changed, a character thanked Noah without pressure, a room or shelf improved and a saved stopping point. Nothing asks the player to spend more, return or hurry, and every reward they see is delivered exactly. The empirical half — whether real players report "I'm glad I played and glad I spent my time" — is measured in the prototype and content playtests (`ASM-015`) and is recorded as **HOLD — awaiting prototype test results** until evidence exists.

## 4. Compliance note

This audit satisfies the Standard preset rule: full table, 34 rows, all `EQ-01..EQ-21` covered, every row PASS with concrete evidence, **0 open FIX**. N/A features (ads, IAP, notifications, retention timers, consent) are explicitly audited rather than omitted. The only non-design evidence is empirical Thank You/Gate 4 validation, which is tracked honestly as pending in `test-notes.md`; it is not a FIX because no rule is violated and no build yet exists.
