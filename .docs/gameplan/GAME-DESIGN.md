# GAME-DESIGN — Bookstore Merge: The Library of Unwritten Worlds

## 0. Document control

- **Game:** Bookstore Merge — The Library of Unwritten Worlds (slug `bookstore-merge`)
- **Output root:** `C:\Work\Game-dev\bookstore-merge\.docs\gameplan\`
- **Repository:** `https://github.com/WaterWheelSite/bookstore-merge` (public; created 2026-12-30). `waterwheel` is a separate public organization with no membership for the authenticated account; `WaterWheelSite` is the accessible portfolio organization that hosts all game repositories (`DEC-022`).
- **Preset:** **Standard** (`ASM-001`; user asked for the complete design and implementation plan in one go)
- **Mode:** one-go — Gates 1, 2, 3 (Batches A-D), 5, mandatory asset engine and Gate 4/6 assessments delivered in one run without waiting for `continue`.
- **Date:** 2026-12-30 · **Status:** design package complete at design level; Gate 4 `HOLD — awaiting prototype test results`; Gate 6 `HOLD — verification pending`.
- **Source:** User brief "Bookstore Merge — The Library of Unwritten Worlds" (`FACT-USER`). No Unity project, playable build, device test, playtest, store submission or legal sign-off exists yet; none is claimed.
- **Rule ownership:** this master document summarises and points to owner files. Where a detail conflicts, the owning file and the gameplay Conflict Order apply. Registers are appended as snapshots; owner files remain authoritative.

## 1. Executive summary

**Bookstore Merge — The Library of Unwritten Worlds** is a cozy 2.5D story-puzzle adventure for ages 8-12 and family/cozy players. Noah, 11, inherits his grandmother Mara's bookshop, *The Marginalia*, and discovers that its unfinished books can be healed. Every evening, torn story leaves can be merged into real Story Pages; four bound pages open a book; inside each book is a hand-painted miniature world where Story Weave gaps must receive the right pages in the right order. Each solved gate recolours a third of the world, and the Heart Page restores the whole diorama and the rescued character who lives there.

Noah learns that Mara was the Last Storykeeper and that **The Silence** erases stories no one remembers. Escaped characters are refugees, not invaders. At the midpoint, **Mr. Fenwick Quill**, a courteous former Last Editor, argues that unfinished stories should be closed gently to spare characters pain. The blank book in Mara's private collection contains no words because it is Noah's own story; in the finale he writes its first line, chooses one of three prewritten last lines, and the shop opens as the Library of Unwritten Worlds.

- **Tagline:** "Some books tell stories. Some books create worlds. And one unfinished book is waiting for you to write its ending."
- **Core promise:** every book you complete becomes a place you can enter; every page you bind visibly heals that place; every restored world makes the bookshop feel more alive.
- **Core rule:** two leaves merge only when Story Thread and tier match; a book opens only when four required pages are bound; a Story Weave heals only when each gap gets the right page in the authored order.
- **Core loop:** choose a book → read its Contents Card → draw, merge, shelve and bind four pages → open the book → walk its 2.5D diorama → solve three Story Weaves → restore the world → earn stars and Lamplight → return to the shop and unlock the next book or room.
- **Win / fail / stopping:** restore all 8 books and choose the last line; **no hard fail state exists** (Press Jam and wrong weaves are reversible with free hints/rewind); every Book Restored screen and the shop hub are clear stopping points.
- **Scope:** 4 chapters × 2 books = **8 book-worlds**, 32 Story Pages, 24 Story Weave gates, 108 starting fragments, 28 story beats, 12 characters, 21 screens, 2 currencies, 5 rooms, 4 trinkets, 8 keepsakes, **206 base visual assets**, **159 animations**, **53 SFX bases / 132 variants**, **22 music tracks/stems**, **427 generated prompt outputs** with zero missing prompts.
- **Model / platforms (assumed):** premium one-time purchase; no ads, IAP, subscription, live ops, notifications or runtime telemetry; Android 9+, iOS 15+ landscape and Windows 10/11 via Steam; touch, mouse/keyboard, gamepad; English launch; no voice-over (`ASM-002`, `ASM-003`, `ASM-016`).
- **Design-stage evidence:** 32 requirements, 22 assumptions, 22 decisions, 15 open questions, 15 risks, 14 policy rows, 34 ethics rows all PASS, 100 test cases specified (0 executed), 25 reward rows, 870 traceability rows, 206 asset register rows, 427 prompt outputs. Data tools: `verify_books.py` PASS 8/8, `simulate_economy.py` PASS 10,000/10,000, `validate_package.py` PASS 22,393 checks.

## 2. Game Profile (owner: `profile.md`)

**Player fantasy:** you are Noah, a young Storykeeper who turns loose story fragments into real pages, opens doorways into living miniature worlds and saves forgotten characters from The Silence.

**Player Needs Profile:** primary explorer, collector and story-lover; secondary relaxer and puzzle mastery seeker. Top needs: **curiosity** (what is inside this book?), **competence** (merge and story-logic insight), **relatedness** (Noah, Scribble, rescued characters). Also autonomy, completion and self-expression. Intentionally not targeted: competition, social comparison, time pressure, scarcity anxiety, power fantasy, grind.

**Experience Hypothesis:** "For story-loving puzzle players aged 8-14 and cozy adventure players, this game delivers the feeling of being a Storykeeper who crafts real pages and watches them bring miniature worlds back to life, through the two-stage merge-and-weave mechanic, and succeeds if at least 4 of 5 target players can explain how a merged page changes a world, want to restore the next book, and rate enjoyment at least 4/5 in the prototype test within one 15-minute session."

| Classification axis | Value |
|---|---|
| Primary experience / genre | Story-driven puzzle adventure |
| Secondary genre influences | Merge-crafting, cozy exploration, narrative restoration |
| Session model | Level session: one book-world is one 10-14 minute level; persistent bookshop hub |
| Content structure | 4 chapters × 2 authored book-worlds; 3 acts and 4 crafted pages per book |
| Dimension | 2.5D: 2D layered side-view dioramas with 3D-looking rendered sprites and soft-depth presentation |
| Camera | Orthographic fixed side-view; gentle horizontal follow; framed Story Weave zoom; no free camera |
| Art style / representation | Stylized hand-painted storybook miniature; rendered 2D sprites on layered planes; tactile papercraft UI |
| Interaction | Tap/click, drag-and-drop, select, point-to-walk, contextual interact, dialogue advance |
| Narrative model | Character-led linear story with authored vignettes and one prewritten final-line choice |
| Complexity | Layered: two deterministic rulesets (merge-craft and weave-order) plus light collection hub; no systemic sim |
| Platform / input | Android 9+, iOS 15+ landscape + Windows 10/11 via Steam; touch, mouse/keyboard, gamepad (`ASM-003`) |
| Business model | Premium one-time purchase; no ads/IAP/live ops/telemetry (`ASM-002`, `DEC-008`) |
| Production scale | Small-to-medium team; 9-12 months, USD 180,000-260,000 planning envelope (`ASM-021`) |
| Preset | **Standard** (`ASM-001`) |

**Audience / safety:** ages 8-12 primary, cozy players 13+ and parent co-play. Family-friendly mild fantasy peril only; no violence, gore, romance, horror, gambling, social pressure, external links, free-text input, accounts or purchases inside the game. The Silence is an absence, not a monster; Quill is friendly and reasoned. **Accessibility:** WCAG 2.2 AA baseline, 4.5:1/3:1 contrast, colourblind-safe thread glyphs and tier notches, reduced motion, sound-off, 150% text, keyboard/gamepad, 48 dp targets, captions, haptics toggle.

**One thing that must be fun:** the moment a page the player merged is placed into its matching Story Gap and the diorama visibly heals, recolours and opens. **Largest design risk:** Bindery preparation feels chore-like (RSK-001); mitigation: 60-120 s presses, page art on every slot, immediate world payoff. **Largest technical risk:** eight four-layer worlds exceed low-end mobile memory/art budget (RSK-005/006); mitigation: one shared stage rig, one active world via Addressables, four-layer atlases, one-world prototype spike. **Smallest prototype:** Book 1 greybox press + 4-layer diorama + 3 weaves + tutorial + result; 5-player Gate 4 session.

## 3. Module Activation Report (owner: `module-activation.md`)

Preset **Standard**; **18 ACTIVE / 5 NOT APPLICABLE / 0 BLOCKED**.

| Module | Status | Reason (short) |
|---|---|---|
| Game understanding and profile | ACTIVE | Core Gate 1 profile and falsifiable hypothesis |
| Mechanics and interaction | ACTIVE | Merge, bind, walk, Story Weave, hints, tutorial, recovery |
| UI and screens | ACTIVE | 21 screens/popups, full flow, UI tokens, components, prefab plan |
| Player experience | ACTIVE | Always-loaded needs and Psych Rationale |
| Prototype and validation | ACTIVE | Gates 1-6; 5-player prototype protocol |
| Reuse audit | ACTIVE | 25-row reuse register; no reusable runtime code/assets in workspace |
| Technical architecture | ACTIVE | Unity 6 LTS, 16 systems, save, determinism, budgets, CI, debug strip |
| Art and asset pipeline | ACTIVE | 2.5D look, 206 base assets, budgets, workflow |
| QA and playtesting | ACTIVE | 100 test cases, simulator result, protocol, smoke list |
| Accessibility and localization | ACTIVE | Measurable rules, English launch, fonts, expansion |
| Ethics | ACTIVE | Full audit `ETH-001..034` over `EQ-01..21`, 0 open FIX |
| Game feel and reward | ACTIVE | Six-step colour combo + 25 reward/comfort rows |
| Level and content design | ACTIVE | 8 fully specified books, validator PASS, pipeline |
| Narrative and world | ACTIVE | Cast, 28 beats, four mystery boxes, three endings |
| Progression and economy | ACTIVE | Lamplight, Keepsakes, 5 rooms, 4 trinkets, 10,000-run simulator |
| Simulation and systems | NOT APPLICABLE | No real-time/agent/physics/systemic simulation; deterministic rules live in `mechanics.md` |
| AI and procedural systems | NOT APPLICABLE | All recipes, worlds, hints and dialogue are authored or solved deterministically; no runtime generation/adaptation/NPC AI |
| Animation and audio | ACTIVE | 159 ANM, 53 SFX bases/132 variants, 22 MUS, 6 HAP |
| Monetization and live ops | NOT APPLICABLE | Premium one-time purchase; no ads, IAP, subscriptions, events or live ops (`DEC-008`, `DEC-017`) |
| Retention | NOT APPLICABLE | No daily rewards, streaks, notifications, timers or events; return by choice (`DEC-017`) |
| Analytics and privacy | NOT APPLICABLE | No runtime telemetry, accounts, SDKs or consent flow; privacy lives in `release-legal.md` §5.2 |
| Release and legal | ACTIVE | Policy register, store checklist, privacy, licences, production plan, 90-day plan |
| Asset prompts | ACTIVE | Mandatory prompt pack, 427 generated outputs + 9 source-only, zero missing |

**Gate 2 reuse outcome:** `reuse-register.csv` has **25 rows**. Workspace inspection found only prior design packages and Python validators, no Unity runtime code, art or audio library. Decisions: the Standard validator/verify/traceability patterns are `EXTEND` or `CONFIGURE`; Unity packages and Gate 4 protocol are `REUSE`/`CONFIGURE` library/templates; all 13 game-specific runtime/asset families (`BM-*`) are `NEW` with no reusable component. No component is claimed to exist without evidence.

## 4. Narrative and World (owner: `narrative.md`)

**Premise and rules:** Noah inherits *The Marginalia* and its unfinished books. A completed book is a door; merged pages are the only things that can fill Story Weave gaps; The Silence is what remains when an unfinished story is forgotten; escaped characters are refugees; the blank book has no words because its ending is unchosen.

**Main cast (`CH-01..CH-05`):** **Noah** (wants to keep the shop alive; fears spoiling stories; learns writing is choosing the next line); **Scribble** (wants to be a real character; talks over silence; learns margin notes are part of the story); **Grandma Mara** (wants Noah to choose his own ending; hid the blank book; learns to trust him); **Captain Wren Marlow** (wants her crew remembered; refuses help; accepts Noah as crew); **Mr. Fenwick Quill** (wants to end unfinished stories to spare pain; equates unfinished with unloved; agrees to wait for the next page).

**World characters (`CH-06..CH-12`):** Tock (clockwork sparrow), Lumi (lantern-keeper), Orin (orchard boy), Vale (glass-city courier), Nima (name-mender), The Stray (patchwork keeper), The First Line (blank page's first voice). Each has a want, flaw and change in `narrative.md` §2.2.

**Arc (`STB-001..STB-028`):** hook and blank book (`STB-001`) → Books 1-2 (`STB-002..007`, chapter 1) → Books 3-4 (`STB-008..013`, chapter 2) → **midpoint twist `STB-014`**: rescued characters are hiding from the Silence and Quill appears with a gentle argument → Books 5-6 (`STB-015..020`, chapter 3) → Book 7 (`STB-021..023`) → Book 8 (`STB-024..027`, Quill's challenge, final weave, required 3-option last-line choice) → epilogue `STB-028`. Every non-choice beat is skippable, at most two short lines, and maps to a level/screen.

**Mystery boxes:** each of the four chapters has a question planted, recalled and answered: why characters leave books (CH-01), what the shop is becoming at night (CH-02), who is closing stories (CH-03), whose story the blank book is (CH-04). **Endings:** `ENDING-01` "To be continued by me.", `ENDING-02` "The end is a door.", `ENDING-03` "Let's read it again." — all lead to the same restored library and all content; only the final epilogue sentence, bookplate title and a 4-second Quill pose differ. **World change:** each gate recolours a third of its diorama, the Heart Page adds the restored overlay, rescued characters join the hub, rooms fill in, and the post-game hub becomes the Library of Unwritten Worlds.

## 5. Core Mechanics (owner: `mechanics.md`)

**Binding Press (`MECH-001`, `MECH-002`).** A 12-slot tray holds leaves with **Story Thread** (name + glyph + colour) and **tier** (1-3, shown by 1-3 notches). Draw the top leaf from the face-up ordered Quire Stack (next two dimmed). Merge two leaves only when thread and tier are identical → one leaf at tier+1, max tier 3. Shelve any tray leaf to the bottom of the stack. Bind an exact thread+tier leaf into a matching empty Contents Card slot; the leaf is removed, wrong slot rejects gently, and the fourth bind completes the card. Undo is unlimited and free, recomputes folds, and never touches an already-restored book's stars. Reset requires a 1.2 s hold + confirmation or the jam path. No discard, no leaf loss; total leaves conserved.

**Stars (`REQ-006`).** 3★ at folds ≤ par, 2★ at par+1..par+2, 1★ above par+2. Book 1 boundary example (par 6): 5 or 6 → 3★, 7 or 8 → 2★, 9+ → 1★. Stars never gate content and never change the fixed 3 Lamplight first-clear grant. **Press Jam:** only when tray has 12, stack is empty, no legal pair, no bindable page and the card is incomplete; recovery bar primary is free Rewind, secondary Reset, Hint explains; no loss. **Press Streak:** productive merges within 4 s escalate feedback steps 1-3 with C5-D5-E5, reset after 4 s idle/invalid; purely audiovisual, no score/currency.

**Story Weave (`MECH-004`).** Each book has 3 gates at x-fraction 0.24/0.52/0.82. Gate A and B take 1 page; gate C takes 2 pages in order. All unused bound pages are available; placing/removing does not consume pages. Bind Story is enabled when all frames are filled and debounced 400 ms; exact order solves and consumes pages, restores the segment, saves the gate mask and unlocks the next gate/Heart Page; mismatch consumes nothing, shows the clue and marks the first wrong frame with an ink dot. No timer, no fail.

**Diorama (`MECH-003`).** One side-view walk lane per world, 120 px/s kinematic walking, no jump/fall/enemy/damage. Tear markers at 0.24/0.52/0.82; Keepsake at an authored secondary spot; interaction range 160 px; tapping from afar walks to the nearest approach point then opens. Each Keepsake grants +1 Lamplight once and records in Collection; re-entering a restored world keeps solved gates and collected state.

**Controls `CTRL-01..CTRL-17`:** select/drag leaf, draw stack, merge, bind page, shelve, undo, reset, hint, move Noah, interact, place page, submit weave, pause, advance/skip dialogue, change settings, restore room, select/replay book. Touch, mouse/keyboard and gamepad map to one action-intent layer. **Objects `OBJ-001..OBJ-017`:** loose/merged leaf, Story Page, Contents Card, Quire Stack, tray, Silence tear, Weave frame, Keepsake Note, Lamplight, Blank Book, restored overlay, shop room, Noah, Scribble, world NPC, hint marker.

**Tutorial `TUT-001..TUT-012`:** one idea per step on Book 1 — goal, draw, thread match, merge, bind, repeat, enter book, walk, interact, place/bind story, hint, payoff. Skippable from step 2 via pause, replayable from Settings, ad-free, no timer, accessibility variants for every prompt. **Hints:** free/unlimited; Press hint from `HintSolver` BFS/A* minimizing folds, returns a legal action or Undo on a jam; Weave hint from authored solution; after 3 wrong weaves or a jam the Hint button pulses once (auto-assist).

**Determinism:** no physics, no random gameplay. Merge, numbers/arrays, tier 1-3; canonical replay 8/8; no device tolerance. **MECH-001..006** each has a Psych Rationale, mastery arc and UX risk in `mechanics.md` §9; **no lose screen** exists.

## 6. Levels and Content (owner: `levels.md`; data: `data/books.json`)

| Chapter | Question | Book / level | World | Tier / type | Pages (thread-tier) | Par | Fragments |
|---|---|---|---|---|---|---|---|
| `CH-01` The First Door | Why do characters leave their books? | `LVL-01-01` The Tidewright's Map | `WLD-01` | Tutorial / tutorial | TIDE-2, CREW-2, WIND-2, TIDE-3 | 6 | 10 |
| `CH-01` The First Door | Why do characters leave their books? | `LVL-01-02` The Clockwork Sparrow | `WLD-02` | Easy / standard | GEAR-2, NOTE-2, BELL-2, GEAR-3 | 6 | 12 |
| `CH-02` The Unremembered | What is the shop becoming at night? | `LVL-02-01` The Kingdom That Forgot Dreaming | `WLD-03` | Medium / standard | LANTERN-2, CROWN-2, DREAM-3, DAWN-2 | 6 | 13 |
| `CH-02` The Unremembered | What is the shop becoming at night? | `LVL-02-02` The Orchard of Echoes | `WLD-04` | Relax / relief | SEED-2, ECHO-2, SONG-2, SEED-3 | 6 | 12 |
| `CH-03` The Borrowed Voices | Who is closing the stories? | `LVL-03-01` The City Under Glass | `WLD-05` | Hard / standard | SIGNAL-3, GLASS-2, SNOW-2, GLASS-3 | 8 | 15 |
| `CH-03` The Borrowed Voices | Who is closing the stories? | `LVL-03-02` The Night Market of Lost Names | `WLD-06` | Medium / relief | LANTERN-2, NAME-2, BARGAIN-2, LANTERN-3 | 6 | 12 |
| `CH-04` The Blank Page | Whose story is the blank book? | `LVL-04-01` The Margin | `WLD-07` | Hard / standard | DOOR-3, KEEPER-2, REFUGE-2, REFUGE-3 | 8 | 16 |
| `CH-04` The Blank Page | Whose story is the blank book? | `LVL-04-02` The Book of Noah | `WLD-08` | Expert / finale | FIRST-3, CHOICE-3, NEXT-2, NEXT-3 | 10 | 18 |

**Structure and curve:** 8 full samples (Standard requires 5-10), 4 chapters × 2; Tutorial 1, Easy 1, Medium 2, Relax 1, Hard 2, Expert 1; relief Books 4 and 6 after ramps; finale Book 8. Target first-try 90% (Books 1), 88% (2), 78-80% (3), 85% (4 relief), 62-68% (5,7 Hard), 80% (6 relief), 58% (8), all `ASM` to validate. New idea cadence: decoy thread, first tier-3 page, two-page final weave, two tier-3 pages, nested thread, 4 decoys, finale. No daily/endless/timed challenge.

**Data and validation (`storybook-schema/1`):** 8 books, 4 chapters, 32 pages, 24 gates, 108 starting fragments. `tools/verify_books.py` — **PASS**: every book solvable with min folds = par (6/6/6/6/8/6/8/10), 4 binds, max tray 10-12 <= 12, star boundaries 3/3/2/2/1, gate A/B 1 page and C 2 ordered pages, all 4 pages used once. Every recipe has a canonical plan and all four pages unique by (thread,tier). Content pipeline: JSON author → validator → narrative check → human play check → acceptance; rejection criteria and 1-1.5 week/book estimate in `levels.md` §5. **Post-launch:** N/A live-ops; support/patches only; optional paid B9-B10 expansion needs new DEC.

## 7. Progression and Economy (owner: `economy.md`)

**Currencies:** `CUR-01` Lamplight (spendable, starts 0, cap 999) — +3 on first restoration of each book (24 total) and +1 per first Keepsake Note (8 total), 32 lifetime maximum. `CUR-02` Keepsake Note — one per world, collectible, converts to +1 Lamplight once and is shown in Collection. No other currency, energy, life, ticket, booster or paid token.

**Sinks:** `RMS-01` Bindery Press Nook 3 (after Book 1), `RMS-02` Reading Corner 3 (after Book 3), `RMS-03` Story Atlas Wall 4 (after Book 5), `RMS-04` Window Seat 5 (after Book 6), `RMS-05` Storykeeper's Desk 5 (after Book 7); `TRK-01..04` shelf trinkets 2 each, purchasable only after `RMS-05`. Rooms total 20; trinkets total 8. All cosmetic. Canonical balance after each book: 0, 3, 3, 6, 5, 3, 1, 4; all rooms restored with base Lamplight only by Book 8. Trinket lock prevents optional spending from delaying rooms; Keepsake Notes fund trinkets. Stars never change grants or unlocks.

**Unlocks:** `BOOK-01` at start; each restored book unlocks the next; chapters at Books 1/3/5/7; Blank Book visible 0/7 from start and Ready at 7/7; Chapter 4 Book 8; final line + post-game library after Book 8. **Simulator:** `tools/simulate_economy.py` — **PASS**, 10,000 sessions, seed 20261230, four purchase policies, note probabilities 0-100%: 0 negative balances, 0 soft locks, 0 duplicate grants, all 5 rooms restored in all 10,000 sessions, 5,447 sessions bought all 4 trinkets, maximum leftover 4.

## 8. Reward and Game Feel (owner: `reward-map.md`)

**Six-step colour combo:** 1 `#F7D774` (C5), 2 `#F5B84B` (D5), 3 `#F08F45` (E5), 4 `#E7684B` (G5), 5 `#D9496B` (A5), 6 `#B35CFF` (C6). Steps 1-3 rise within a Press Streak (max 3 productive merges in 4 s); step 4 is a local strong success; step 5 a segment/Heart Page restore; step 6 reserved for milestones: world fully restored, room restored, finale line. Each has particle sprite `AST-VFX-005..010`, animation `ANM-VFX-001..006`, haptic, shape backup and reduced-motion static card. No step 6 as resting state, no 4-6 back-to-back, 150-300 ms quiet dips before payoffs.

**Reward map:** 25 rows `DM-001..DM-025` cover leaf pick, merges, streak ×2/×3, page bind, card complete, book opens, enter world, tear open, page place, gate solved, segment restore, Heart Page, full world restore (level 5), result, stars, Lamplight count-up, Perfect Binding, room restore (level 5), Keepsake, chapter ribbon, hint, gentle retry comfort, ending confirmation (level 6). Every row has exact timing, frequency, need + principle + evidence strength, reduced-motion alternative and colour step or N/A. Reward value never depends on payment or chance.

## 9. Screens and UI (owner: `screens-and-ui.md`)

**21 screens/popups:** `SCR-BOOT-01` splash; `SCR-MENU-01` main menu; `SCR-HUB-01` shop hub; `SCR-HUB-02` Story Atlas/Book Select; `SCR-HUB-03` room restore; `SCR-HUB-04` Storykeeper's Desk/Blank Book; `SCR-BIND-01` Binding Press; `SCR-BIND-02` Contents Card detail; `SCR-BIND-03` Bindery pause/help; `SCR-WORLD-01` diorama; `SCR-WORLD-02` Story Weave (+ final choice); `SCR-WORLD-03` story beat; `SCR-WORLD-04` world pause; `SCR-WORLD-05` Keepsake Found; `SCR-RESULT-01` Book Restored; `SCR-RESULT-02` epilogue/credits; `SCR-SYS-01` Settings; `SCR-SYS-02` Credits & Licences; `SCR-SYS-03` Collection; `SCR-SYS-04` Tutorial overlay; `SCR-SYS-05` confirm/error popup.

**Flow and popups:** Splash → Menu → Hub → Atlas → Bindery → World → Result → Hub; popups/pause/settings/tutorial overlay as specified. Back closes the top popup first; in gameplay Back opens pause; Android/Esc/Start parity; 300 ms navigation debounce and 400 ms Bind Story debounce; focus loss pauses/saves/cancels drag. No ad, shop, IAP, consent, notification, daily reward, rate prompt or parent gate exists; reasons recorded. **Design tokens:** parchment/ink/teal/gold, ink-soft 5.03:1-6.87:1, cream on primary 5.42:1, cream on secondary 5.36:1, focus 5.22:1+, disabled 4.76:1; typography Fraunces display + Atkinson Hyperlegible body, body 26 px, 100/125/150% scaling; 1920×1080 reference, 4:3-21:9 range, 8 px spacing; 5-resolution matrix `RES-01..RES-05`; full component table and Unity scene/prefab plan (`PF-UI-01..12`, `PF-GP-01..11`, `PF-FX-01`, `PF-SYS-01..02`).

## 10. Art and 2.5D Look (owner: `art-assets.md`; register: `data/asset-register.csv`)

**Art direction:** tactile, candlelit, papercraft, inked, wonder-worn. Fixed top-left 45-degree warm light, 4 px `#243047` outline, 3-layer paper depth, soft 6/8 px shadow at 28%, 3-stop gradients, 8% paper grain, top-face 8-12% perspective cue, 4-layer parallax (0.15/0.40/0.80/1.20) plus restored overlay, E0-E3 elevation stack, 8 px primary/6 px icon press travel. Final art has no flat unshaded rectangles, no photorealism, no neon cyberpunk, no gambling/slot/casino imagery, no existing IP or baked text. **Eight world identities** (coast, clocktower, dream kingdom, echo orchard, glass city, night market, patchwork Margin, blank-book dawn) each have a palette, signature instrument, ambient motif, 4 layer prompts and a restored landmark.

**Inventory (206 base visual assets):** 60 UI (102 state outputs), 11 hub (4 layers, 5 rooms, Blank Book, shelf wall), 40 world (8 × 5), 12 character portraits, 61 objects (leaf tiers, 29-glyph atlas, 32 page cards, 9 covers, 8 keepsakes, 4 trinkets, stack top, stamp, Heart Page pedestal), 12 VFX, 10 store art. Animation sheets 25, SFX outputs 132, music 22. **Budgets:** active texture <=100/124/156 MB, install <=450/500/800 MB, atlases 2048² with 4 px padding, no mipmaps, source layered files retained. **Placeholder policy:** prototype `TEMP-ASSET-*` allowed only in greybox; zero in final pack, release audit fails on any; none ship.

## 11. Animation, Audio and Haptics (owner: `animation-audio.md`)

**Animation:** 159 rows = 134 procedural/state + 25 generated character sheets. Categories: 6 screen transitions, 30 UI, 6 hub, 4 map, 16 Bindery, 15 world, 25 character, 9 VFX, 4 camera, 36 ambient (4 hub + 32 world layers), 3 tutorial, 5 end. Every row has trigger, duration, easing, loop, layers, interrupt, reduced-motion alternative, sound ID (or N/A, though our rows use real SFX or N/A), haptic and priority. Buttons have idle, hover, focus, press, release, disabled, locked, success, error; 8 px primary / 6 px icon travel; release 180 ms with 4% overshoot. No lose sequence exists.

**Audio:** 53 SFX bases → **132 variants** (UI 12, BIND 12, WORLD 10, CHAR 15, AMB 4); 3-4 variants for repeated actions with 2-4% pitch variation, 2 for rare cues, 1 for loops; pentatonic Press Streak C5-D5-E5; quiet dips 150-300 ms. **Music:** 22 tracks/stems = hub `MUS-001`, press `MUS-002`, world base `MUS-003..010`, matching Heart Stems `MUS-011..018`, stinger `MUS-019`, post-game hub `MUS-020`, epilogue `MUS-021`, Silence layer `MUS-022`. Mixer Master 0 / Music -2 / SFX -1 / UI -3 / Voice -2 dB, target -16 LUFS and <-1 dBTP, 16 voice cap, 6 dB duck under big stingers, streamed music, loss focus handling, full sound-off. **Haptics:** `HAP-001..006`, independent toggle, never sole feedback.

## 12. Unity Technical Plan (owner: `technical-plan.md`)

**Baseline:** Unity 6 LTS (pin exact verified `6000.0.x` at bootstrap, OQ-005), URP 2D Renderer, IL2CPP/ARM64, Android 9+/iOS 15+/Windows 10-11 x64, Input System, TextMeshPro, Unity Localization, Addressables, Test Framework, JSON source of truth + ScriptableObject catalogs. **Layers:** Domain (pure C# rules) → Application → Infrastructure/Presentation; Content read-only; no global mutable game state. **16 systems:** input, catalog, press domain, hint solver, weave validator, diorama, progression, save, UI stack/focus, tutorial, animation, audio/haptics, accessibility, localization, error boundary, build validator. Ads/IAP/analytics/consent/notification/network/cloud/social are explicitly absent, no SDK or permission.

**Save:** local `save.json` + `save.bak`, schema `bookstore-merge-save/1`, max 64 KB, atomic temp→backup→replace→read-back hash, debounce 250 ms, save after every settled action/gate/claim/purchase/ending/settings/pause, load fallback to backup, plain-message retention, migration chain, clock N/A (no timers), no network/account. Press state, gate masks, first-clear flags, best stars, Lamplight, rooms, trinkets, ending, beats, settings, tutorial are stored.

**Determinism:** no physics-dependent outcomes; pure finite-state rules; 100-replay state hash test planned; `verify_books.py` and 10,000-run ledger simulator already pass. **Budgets (`ASM`):** 60 FPS target/30 floor; working memory <=350/500/700/800 MB; draw calls <=120/150/180/200; cold start <=6/5/4 s; book load <=3/2.5/2 s; restart <=1 s; GC <=1 KB/frame; 30-minute soak stable. **Build/CI:** content validate → EditMode → build dev → PlayMode → build release → artifact audit (no debug/cheat/TEMP-ASSET/network/PII) → internal deploy. Debug menu 8 tools wrapped in `#if DEVELOPMENT_BUILD || UNITY_EDITOR`, stripped by release audit. Store patch is rollback; no remote kill switch.

## 13. Accessibility and Localization (owner: `accessibility-localization.md`)

**Accessibility:** WCAG 2.2 AA; contrast normal >=4.5:1 and large/essential >=3:1 with all body pairs >=5.03:1; colourblind-safe thread palette + always-on glyph/name/tier notches; high contrast (6 px outline, noise removed); reduced motion replaces every `ANM`; sound-off whole game; 100/125/150% text with reflow; screen-reader labels/roles/state; keyboard/gamepad full traversal; 48×48 dp targets; one-hand primary placement; captions; photosensitivity <=3 flashes/s and no full-screen white flash; haptics toggle; safe pause/exit. 15 measurable areas each link to `TC-A11Y-*`.

**Localization:** launch **English only** (`DEC-016`); every player string uses a unique key (`ui.*`, `story.stb_###`, `weave.*`, `page.*`, `book.*`, `world.*`, `room.*`, `ending.*`, `bookplate.*`, `tutorial.*`, `error.*`); no text baked into art except the brand wordmark `AST-UI-060` and the letter-A pictogram `AST-UI-038`; Fraunces and Atkinson Hyperlegible (SIL OFL 1.1); 30-40% expansion, pseudo-localization at 140% and 5-resolution/150% tests; RTL N/A at launch; ICU plurals; fonts/glyphs/licences recorded.

## 14. Ethics Audit (owner: `ethics-audit.md`)

**Result: 34 rows, all PASS, 0 open FIX, covering all 21 `EQ-01..EQ-21`.** Scope includes all 6 mechanics, 21 screens groups, 25 reward rows, hints/undo/assist, premium model, no ads/IAP/notifications/retention timers/consent, child safety, accessibility modes and Thank You Test. N/A features are audited explicitly rather than omitted. Evidence is concrete to design file sections, IDs and tests. **Thank You Test (design answer): yes** — a session ends with a restored world, a thanking character, a visible shop change and a saved stop, with no request to spend, hurry or return. Empirical player answer is Gate 4 (`HOLD`). Re-audit any changed mechanic/copy/price/screen/accessibility/save/platform feature.

## 15. QA, Playtesting and Gate Status (owner: `test-notes.md`)

**Test plan:** 100 actual test cases in 16 areas; every requirement has verification and test IDs; 12-case P0 regression smoke list; device matrix low/mid/high Android + notched phone + iPhone + Windows + 4:3 tablet; browser N/A (no web build); 4 exploratory charters; evidence log records build hash, device/OS, input, accessibility mode, date, initials and result, stored without personal data.

**Simulators/validators (actual runs):** `tools/verify_books.py` PASS 8/8 books, 32 pages, 24 gates, 108 fragments, par 6/6/6/6/8/6/8/10, max tray 10-12. `tools/simulate_economy.py` PASS 10,000/10,000 sessions, 0 negative/softlock/duplicate, 5,447 bought all trinkets, max leftover 4. `tools/validate_package.py` PASS 22,393 checks across 31 package files plus README/tools. Ad simulator N/A (no ads); physics repeatability N/A (no physics; 100-run state-hash replay planned).

**Gate 4 prototype test:** 5 target players aged 8-12 primary with guardian consent/assent and at least two low-skill/accessibility testers; 15-minute Book 1 greybox; criteria 4/5 understand, 4/5 want next, median enjoyment >=4, median fairness >=4, zero P0. **Outcome: `HOLD — awaiting prototype test results`** — no prototype build exists, no session has run, no score is invented.

**Gate 6 release readiness:** **`HOLD — verification pending`**. Design package deliverables and ethics are complete, but no build, device/performance test, accessibility pass, content playtest, legal/privacy review, trademark clearance, store submission, screenshot/trailer capture or runtime test exists. Release checklist and owners are in `test-notes.md` §7 and `release-legal.md` §7. No P0/P1 defect list exists yet because no build exists, not because defects are cleared.

## 16. Release, Legal and Production (owner: `release-legal.md`)

**Policy register:** 14 rows `POL-001..POL-014`, checked 2026-12-30, next review 2027-03-30, with real official policy URLs, conservative values and owners. Coverage: Google Play API/data safety/families/IARC/paid pricing; Apple SDK/review, privacy details, age rating, paid pricing; Steam store page/content survey; IARC/PEGI/ESRB; COPPA; GDPR/CCPA. Verify current platform policy at every submission.

**Store and launch:** premium one-time purchase, no ads/IAP/timers; target ESRB E / PEGI 7 / IARC 7+ with mild fantasy peril, child-directed treatment; store checklists per platform with exact generated capsule/icon assets `AST-STORE-001..010`, 6 real-build screenshots `AST-SHOT-001..006`, 30 s trailer `AST-VIDEO-001`, exact short/subtitle/Steam short/long descriptions, feature bullets, keywords, categories, no competitor overclaim, 30 s storyboard with hook in first 3 s and no ending spoiler.

**Privacy/data:** no developer-operated personal data collection; local `save.json` only; optional out-of-game support email; aggregate store-console crash/sales reports. No accounts, ads, analytics, cloud, external links, UGC, free-text, camera, microphone, contacts or location. Consent N/A with reason; children's rules and parent gate N/A reason documented; COPPA/GDPR-K and GDPR/CCPA review planned with legal counsel. No ad/IAP disclosures needed beyond truthful "No ads · No in-app purchases · No timers".

**Licences/IP:** 12-row licence register (Fraunces OFL, Atkinson Hyperlegible OFL, six Unity packages, Python tooling, generated/commissioned art and audio); every third-party item listed with proof/date. Design-level originality complete; formal trademark/similarity search for "Bookstore Merge" and "The Library of Unwritten Worlds" is `OQ-007`, not claimed clear. Commission/AI provenance and work-for-hire assignment required before use (`OQ-008`).

**Production:** M0 design 2 wks → M1 prototype 4 wks → M2 vertical slice 8 wks → M3 content production 16 wks → M4 beta/accessibility/content lock 6 wks → M5 soft launch 3 wks (Canada/Australia/NZ, 2-4 weeks, store console + voluntary survey only; Continue/Tune/Fix/Stop gates) → M6 launch 3 wks → M7 90 days. Total 9-12 months. Budget `ASM` $180k-$260k (people $125-170k, external art $20-28k, audio $6-10k, tools $2-4k, QA devices $3-5k, store/legal $2-6k, marketing $5-10k, contingency $17-27k). Cut list: B9-B10, extra languages, voice-over, photo mode, cloud save, daily puzzle, events, multiplayer, extra store art, merchandise. 90-day plan: weeks 1-2 stability/hotfix, 3-4 tune from evidence, 5-8 quality patch 1.1, 9-12 expansion evaluation + satisfaction review; store patch is rollback, no live-ops kill switch claimed.

## 17. Asset Engine (owner: `asset-engine.md`)

**Coverage result: PASS — zero missing prompts.** 427 generated outputs = 248 visual (UI states + hub/world/characters/objects/VFX/store) + 25 character sheets + 132 SFX variants + 22 music tracks/stems. Source-only: 9 = 2 fonts + 6 real-build screenshot plans + 1 trailer plan. All 134 procedural ANM IDs are accounted for in the source-only/procedural table. 0 missing assets, 0 prompt check failures, 0 `TEMP-ASSET`. Batches: UI (Batch 1), hub/world layers (2), portraits (3), objects/VFX/pages (4), 25 character sheets (5), SFX variants (6), music (7), store art (8), source-only (10). Every visual prompt repeats 2.5D style anchor, top-left 45°, 4 px outline, 3-layer depth, shadow, palette, dimensions, composition and negative prompt; only `AST-UI-060` wordmark has required exact text.

---

## 18. Register snapshots

### 18.1 Assumptions (`ASM`)

| ASM ID | Assumption / value | Why assumed | Impact if wrong | Validation plan | Status |
|---|---|---|---|---|---|
| `ASM-001` | Output preset is **Standard**. | User asked for a complete design and implementation plan in one go; Standard is the skill default when no preset is named. | Prototype or Full would change depth, not module coverage. | Confirm with product owner at Checkpoint 2; record a DEC if changed. | Open |
| `ASM-002` | Business model is premium one-time purchase with no ads, IAP, subscription, live ops or telemetry. | Protects the child-friendly, calm promise and keeps scope small. | A free/monetized model would require monetization, retention and analytics modules and a new ethics audit. | Product-owner decision in OQ-001; store pricing research. | Open |
| `ASM-003` | Launch platforms are Android 9+, iOS 15+ (landscape) and Windows 10/11 desktop via Steam; inputs are touch, mouse/keyboard and gamepad. | Matches the portfolio's mobile-first pattern and the 2.5D diorama presentation. | Adding web or console adds ports, policy rows, input and performance test matrices. | Product-owner confirmation in OQ-002; platform policy review. | Open |
| `ASM-004` | Primary audience is ages 8-12 with secondary cozy players 13+ and parent co-play. | Storybook tone, reading length and puzzle complexity target this band. | A younger band needs simpler copy and more read-aloud support; an older band expects harder puzzles. | Playtest with 5 target players and 2 accessibility/low-skill testers. | Open |
| `ASM-005` | One book takes 10-14 minutes; one session is 12-18 minutes. | 6-10 folds plus three weave gates and walking should fit a short cozy session. | Longer books risk fatigue; shorter books may feel thin for a premium price. | Timed prototype and vertical-slice playtests; record median and range. | Open |
| `ASM-006` | Press tray capacity is 12 slots for all eight books. | Fits one screen on a 16:9 phone without scrolling and keeps the slot-planning light. | Larger capacity reduces the planning challenge; smaller capacity raises jam frequency. | Prototype playtest; test 12 vs 15 slots with Book 5 recipe. | Open |
| `ASM-007` | Star thresholds are 3★ at folds ≤ par, 2★ at par + 1 to par + 2, 1★ above par + 2. | Gives mastery feedback without gating story or demanding perfection. | Tighter thresholds may feel punishing; looser thresholds remove mastery meaning. | Compare star distribution in Book 1-3 playtests; check 3★ is achievable first try by at least 50% of testers. | Open |
| `ASM-008` | Par folds per book runs from 6 (Books 1-3) to 10 (Book 8), with 12-18 starting fragments. | Scales lightly across eight books while keeping presses under two minutes. | Too flat a curve makes later books feel repetitive; too steep breaks the cozy promise. | Solver check of all recipes; playtest first-try completion and folds used per book. | Open |
| `ASM-009` | Reset Book requires a 1.2-second hold or explicit confirmation popup. | Prevents accidental loss of press progress during a cozy session. | Too long feels sluggish; no guard causes accidental resets. | Usability check with 5 testers; adjust to 0.8-1.2 s. | Open |
| `ASM-010` | Press Streak escalates when productive merges occur within 4 seconds of each other, up to step 3; idle 4 seconds resets. | Adds feedback juice without changing rules, score or rewards. | Too fast a window pressures players; too slow never triggers. | Prototype observation of merge cadence; tune 3-5 s. | Open |
| `ASM-011` | Each first-time book restoration grants 3 Lamplight; shop rooms cost 3, 3, 4, 5 and 5; each Keepsake Note grants 1; each shelf trinket costs 2. | Ensures every functional room is affordable from book rewards alone, with Keepsakes funding optional trinkets. | Any shortfall creates a soft lock; a surplus removes the meaning of restoration choices. | Deterministic ledger test across all 8 book prefixes; verify minimum balance never < 0. | Open |
| `ASM-012` | Each world contains exactly one Keepsake Note granting +1 Lamplight. | Gives a light optional collection layer without clutter. | More notes need more art and balance; fewer reduce exploration reward. | Content validator; check 8 notes and 8 trinket purchases (4 × 2). | Open |
| `ASM-013` | Unity 6 LTS with URP 2D Renderer, Input System, Localization, Addressables, TextMeshPro and Unity Test Framework. | Stable 2D pipeline with built-in accessibility, data and test support. | A different Unity version or render pipeline changes package APIs and build steps. | Pin exact LTS patch and package versions at bootstrap (OQ-005). | Open |
| `ASM-014` | Performance budgets are 60 FPS target / 30 FPS floor, 350 MB low-end Android memory, 450 MB Android build, 3 s book load, 1 s restart and 30-minute soak with no leak. | Concrete starting limits for a layered 2D game on low-end phones. | Tighter limits require simpler layers; looser limits raise device reach risk. | Profile on low/mid/high Android, iPhone and Windows in the vertical slice. | Open |
| `ASM-015` | Gate 4 pass test uses 5 target players and the skill thresholds: 4/5 understand, 4/5 want more, median enjoyment ≥4/5, median fairness ≥4/5, zero P0 blockers. | Standard prototype validation threshold. | A smaller sample gives weaker evidence; a larger sample costs more. | Run the protocol in `test-notes.md`; record per-participant results without personal data. | Open |
| `ASM-016` | English is the only launch language; localization keys and 40% expansion room are built from day one. | Keeps launch scope small while preserving later localization. | Adding languages at launch needs fonts, translation and in-context QA. | Pseudo-localization pass; product-owner decision in OQ-010. | Open |
| `ASM-017` | Launch price tier is USD 7.99-equivalent premium on mobile and Steam, with regional store pricing. | Reflects a 6-8 hour authored premium story-puzzle. | A lower price changes revenue model; a higher price needs more content or replay value. | Store price research and wishlist/playtest value survey; OQ-011. | Open |
| `ASM-018` | Story beats are at most two short lines of 12 words or fewer per line, at a target age-8 reading level. | Keeps dialogue skippable, readable and easy to localize. | Longer beats raise reading load and localization cost. | Read-aloud test with 5 target players; Flesch-Kincaid grade ≤4 on English text. | Open |
| `ASM-019` | Target first-try book completion is about 90% for Books 1-2, 70-80% for Books 3-5 and 55-70% for Books 6-8, with hints available. | Light sawtooth difficulty appropriate for a cozy audience. | If real completion is much lower, add onboarding or reduce decoys; if near 100%, later books feel flat. | Vertical-slice playtests; adjust recipes by DEC. | Open |
| `ASM-020` | Parallax factors are far 0.15, mid 0.40, near 0.80 and foreground 1.20; reduced motion sets all to 0. | Produces visible depth without heavy camera motion. | Higher factors increase motion discomfort and rendering work. | Motion-comfort check in prototype; tune per world within ±0.05. | Open |
| `ASM-021` | Production takes 9-12 months with a small cross-functional team and USD 180,000-260,000 budget. | Planning envelope only; no vendor quotes exist. | A smaller budget requires fewer worlds or contracted art; a larger one extends polish/marketing. | Re-estimate after vertical slice and vendor quotes; OQ-008. | Open |
| `ASM-022` | Save data stays under 64 KB and is written atomically as JSON with one backup copy. | Progress is small: book states, best stars, Lamplight, rooms, notes, settings, ending line. | Extra saved state such as per-action replay logs would exceed the simple schema. | Save schema review; test with maximum records and interrupted writes. | Open |

### 18.2 Decision Log (`DEC`)

| DEC ID | Date | Decision | Alternatives considered | Evidence | Conflict resolved | Affected IDs | Owner |
|---|---|---|---|---|---|---|---|
| `DEC-001` | 2026-12-30 | Use the **Standard** preset and deliver Checkpoints 1-3 in one-go mode. | Prototype; Full production. | User asked for complete design and implementation plan in one go; skill default is Standard. | Depth default versus user request for completeness: Standard gives full active-module coverage without Full sign-off overhead. | All | Product owner |
| `DEC-002` | 2026-12-30 | Make the core loop two interlocked stages: merge loose leaves into four Story Pages, then weave those pages into the book's 2.5D diorama. | Merge-only with story as reward; exploration-only restoration; free-form decoration. | User brief names merging books, torn pages, illustrations, ink and entering worlds; a two-stage loop makes the merged pages the cause of world change. | "Bookstore Merge" title versus story-driven adventure: both are core, not one as a wrapper. | REQ-001, REQ-004, REQ-007, MECH-001..004 | Game designer |
| `DEC-003` | 2026-12-30 | Ship 4 chapters × 2 books = 8 book-worlds; each book is one level with 4 pages, 3 Story Weave gates and 3 acts. | 12 smaller books; 6 larger books; open sandbox. | Standard needs 5-10 sample content units; 8 distinct worlds fit a small-team art budget and support a 6-8 hour story. | Scope versus "each restored book is a distinct world": eight full worlds are kept distinct rather than reusing worlds with palette swaps. | LVL-01-01..LVL-04-02, WLD-01..WLD-08, CH-01..CH-04 | Game designer |
| `DEC-004` | 2026-12-30 | Use no hard fail state. Press Jam and wrong Story Weave are local and reversible; hints, undo and reset are always free. | Lives/energy; timed press; fail screen with retry. | Cozy child-friendly promise; ethics rules 4, 7, 8; no monetization lever exists. | Challenge versus pressure: slot planning supplies light challenge without punishment. | REQ-005, REQ-009, REQ-015 | Game designer |
| `DEC-005` | 2026-12-30 | Fix the Press tray at 12 slots and make the Quire Stack an ordered queue with free shelving to the bottom. | 4×4 grid; random refill; endless leaf supply. | Deterministic ordered queue makes every recipe solvable and replay-verifiable; 12 slots fits a 16:9 screen and keeps presses to 60-120 s. | Random merge satisfaction versus reproducible puzzle validation: authored queues win. | AST-UI-019, AST-UI-020, OBJ-001..004 | Game designer |
| `DEC-006` | 2026-12-30 | Stars are mastery feedback only; they never gate books, rooms or the finale and are not a currency. | Stars unlock chapters; stars buy upgrades. | Ethics rule 5 and no-fail promise; avoids punishing players who finish with extra folds. | Mastery reward versus accessibility: all story content is reachable with 1 star. | REQ-006, REQ-014 | Product owner |
| `DEC-007` | 2026-12-30 | Use only Lamplight as a spendable currency plus Keepsake Notes as collectibles; no Ink, Gems or energy. | Ink as second currency; no currency at all. | One currency keeps the bindery about story, not stock management; Lamplight gives the hub visible restoration. | "Shop becomes a magical hub" versus economy module: light hub economy with no grind. | CUR-01, CUR-02, RMS-01..RMS-05, TRK-01..TRK-04 | Game designer |
| `DEC-008` | 2026-12-30 | Premium one-time purchase; no ads, IAP, subscriptions, live ops, notifications, runtime telemetry or third-party SDKs. | Ad-supported with rewarded hints; IAP hint packs; free demo plus unlock. | Child audience, ethics rules 1-5, 10, 12, 14; avoids consent and ad-policy scope. | Business-model ambiguity resolved conservatively. | REQ-030, REQ-031; monetization/retention/analytics N/A | Product owner |
| `DEC-009` | 2026-12-30 | Render 2.5D as 2D layered side-view dioramas with 3D-looking sprites, soft bevels and four parallax planes; no runtime 3D meshes. | Full 3D low-poly dioramas; pure flat 2D. | Eight worlds on low-end mobile favour a 2D renderer; user asked for 2.5D exploration; dimension-and-camera guide requires explicit 2.5D definition. | 2.5D ambition versus mobile budget: layered 2D achieves the look at lower cost. | REQ-026, ANM-AMB-001..036 | Art director |
| `DEC-010` | 2026-12-30 | Keep the main story linear with authored vignettes; give the finale three prewritten last-line choices that change the epilogue sentence and bookplate. | Branching chapters; free-text ending; single fixed ending. | User twist requires Noah's ending to feel unwritten; free text adds moderation, privacy and localization risk for children. | Agency versus safety/localization: bounded choice, no personal data. | REQ-012, ENDING-01..03, STB-027 | Narrative designer |
| `DEC-011` | 2026-12-30 | Portray The Silence as absence and Mr. Fenwick Quill as a friendly, reasoned antagonist who wants to spare characters from unfinished pain. | Monster villain; faceless cosmic evil; no antagonist. | Narrative module requires warm tone and friendly antagonists; child audience. | Stakes versus age-appropriateness: emotional stakes without horror. | CH-05, STB-014, STB-025, STB-027 | Narrative designer |
| `DEC-012` | 2026-12-30 | Target Android 9+, iOS 15+ and Windows 10/11 via Steam, with touch, mouse/keyboard and gamepad parity. | Web-first; console; mobile only. | Portfolio pattern and Unity 2D fit; three platforms keep the test matrix realistic. | Reach versus QA cost: three platforms are verifiable by a small team. | POL-001..POL-014; REQ-002, REQ-018, REQ-032 | Product owner |
| `DEC-013` | 2026-12-30 | Save locally only, atomic JSON with one `.bak`, schema version 1 and a migration chain; no cloud save or account. | Platform cloud save; account sync. | Offline child-safe promise; small state under 64 KB; avoids privacy/account scope. | Convenience versus privacy/scope: local save wins. | REQ-017, SAVE-01 | Technical lead |
| `DEC-014` | 2026-12-30 | Reuse only the portfolio's documentation structure and Python validation approach; mark all Unity runtime systems and art/audio `NEW`. | Claim unverified shared Unity packages; rebuild the validator from scratch. | Workspace inspection found design packages and Python tools, no Unity runtime code or shared art/audio library. | Reuse requirement versus evidence: no component claimed without evidence. | `reuse-register.csv` | Technical lead |
| `DEC-015` | 2026-12-30 | Adopt WCAG 2.2 AA targets, 48 dp touch targets, 150% text, full sound-off and reduced-motion playthroughs, colourblind-safe glyphs and tier notches. | WCAG A only; colour-only thread coding; sound-dependent cues. | Accessibility module mandatory rules and child audience. | Visual simplicity versus accessibility: glyphs and notches always accompany colour. | REQ-019..REQ-022, A11Y-01 | Accessibility lead |
| `DEC-016` | 2026-12-30 | Launch in English only, with localization keys, fonts and 40% expansion capacity built in. | English + Spanish + French at launch; six-language launch. | Standard allows a chosen launch set; small-team scope and no localization vendor yet. | Broad reach versus launch scope: one language now, ready for translation later. | REQ-023, LOC-01 | Product owner |
| `DEC-017` | 2026-12-30 | No live-ops calendar. Post-launch is support, patches and an optional paid expansion only after evidence and a new DEC. | Seasonal events; daily puzzles; free content cadence. | No retention/monetization modules; calm, complete premium product. | Longevity versus scope/ethics: finish the authored game, then decide. | Release §4 | Product owner |
| `DEC-018` | 2026-12-30 | Use the "candlelit papercraft" 2.5D look: top-left 45° light, 4 px `#243047` outline, 6-10 px bevels, parchment surfaces, ink-and-gold accents. | Flat storybook UI; full painted-no-outline; neon sci-fi. | One consistent system across hub, eight worlds and UI makes generated assets cohere; sci-fi world uses palette accents within the same rules. | World variety versus coherent identity: shared depth rules, per-world palette. | Art tokens, AST-*, ANM-* | Art director |
| `DEC-019` | 2026-12-30 | Keep one machine-readable source of truth for book recipes (`data/books.json`) and one generator for the asset inventory, animation/audio tables, asset prompts and traceability. | Hand-maintain each document. | Prevents ID/count drift across 8 books, 205 base assets and 100 tests. | Speed versus consistency: generation plus validation wins. | `tools/*`, `data/*` | Technical lead |
| `DEC-020` | 2026-12-30 | Use 4 story threads or fewer per book, each with a distinct glyph, and tiers 1-3 shown by 1-3 notches; no thread is identified by colour alone. | Six colour-only threads; no tier symbols. | Solvability, readability and colourblind requirements; 3-4 threads keep a tray scannable. | Merge variety versus readability: fewer threads, deeper tiers. | OBJ-001..004; A11Y-02 | Game designer |
| `DEC-021` | 2026-12-30 | Every book completion awards 3 Lamplight on first clear; stars do not change the amount; room costs total 20 and optional trinkets total 8. | Stars multiply Lamplight; random bonus drops. | Balance requires a guaranteed positive path and no randomness; 8 × 3 = 24 covers 20 functional + 4 trinkets before optional notes. | Mastery reward versus no-fail economy: first-clear grant is fixed. | CUR-01, RMS-01..05, TRK-01..04 | Economy designer |
| `DEC-022` | 2026-12-30 | Use `WaterWheelSite/bookstore-merge` as the publishing target because the authenticated account belongs to `WaterWheelSite` and has no membership in the separate public `waterwheel` organization. | Publish to `waterwheel/bookstore-merge`; wait for access. | `gh api user/orgs` lists `WaterWheelSite`; `gh api orgs/waterwheel` exists but membership returns 404; all portfolio game repos sit under `WaterWheelSite`. | User's "waterwheel organization" wording versus actual accessible organization: publish to the accessible portfolio org and flag the difference. | Repository target | Maintainer |

### 18.3 Open Questions (`OQ`)

| OQ ID | Question | Why it blocks | Options | Owner | Needed by | Status |
|---|---|---|---|---|---|---|
| `OQ-001` | Confirm Standard preset, premium one-time purchase and no ads/IAP/telemetry. | Locks scope, store disclosures and module set. | Confirm defaults; switch to free/ad-supported; switch to Prototype or Full. | Product owner | Design sign-off | Open |
| `OQ-002` | Confirm Android + iOS + Windows/Steam as launch platforms. | Drives policy rows, build pipeline, QA device matrix and store copy. | Three-platform plan; mobile only; add web or console. | Product owner | Vertical-slice start | Open |
| `OQ-003` | Confirm primary age band 8-12 versus 6-9 or 10-14. | Affects reading level, puzzle complexity, store rating copy and playtest recruitment. | 8-12 primary; 6-9 with read-aloud; 10-14 with harder Expert books. | Product owner / narrative designer | Prototype recruitment | Open |
| `OQ-004` | Recruit five target players with guardian consent and at least two low-skill or accessibility testers. | Gate 4 cannot pass without real playtest evidence. | School/community playtest; family-and-friends panel; external playtest vendor. | Producer / QA lead | Prototype test | Open |
| `OQ-005` | Pin exact Unity 6 LTS patch and package versions (URP, Input System, Localization, Addressables, Test Framework). | Exact APIs, build steps and performance vary by patch. | Latest verified 6000.0 LTS patch; newer LTS if validated. | Technical lead | Project bootstrap | Open |
| `OQ-006` | Verify current Google Play, Apple and Steam policy limits at submission. | Store limits and rating questionnaires change over time. | Re-check every `POL` row and update package if needed. | Release manager | Beta submission | Open |
| `OQ-007` | Complete trademark and name clearance for "Bookstore Merge" and "The Library of Unwritten Worlds". | Name conflicts can require renaming before store assets are finalized. | Clear; rename subtitle; rename main title. | Legal reviewer | Store asset lock | Open |
| `OQ-008` | Decide art and audio sourcing: internal, commissioned or AI-assisted with human review. | Cost, licence, disclosure and schedule depend on sourcing. | Internal team; commission; AI-assisted with recorded provenance and review. | Producer / art director | Vertical-slice end | Open |
| `OQ-009` | Confirm no voice-over at launch; dialogue uses text plus non-verbal character sounds. | Voice-over changes budget, localization, asset count and credits. | Text + non-verbal sounds; English voice-over; full localized voice-over. | Product owner / audio designer | Vertical-slice end | Open |
| `OQ-010` | Choose post-launch localization languages after English. | Fonts, store metadata and localization QA depend on the list. | Spanish + French + German; add Portuguese and Italian; stay English-only. | Product owner | Launch minus 4 months | Open |
| `OQ-011` | Confirm launch price tier and regional strategy. | Store page, disclosures and revenue planning depend on price. | USD 7.99-equivalent; USD 5.99; USD 9.99. | Product owner | Store page creation | Open |
| `OQ-012` | Verify mobile back gesture, notch/safe-area and low-memory behaviour on physical devices. | Emulators do not prove platform lifecycle or safe areas. | Device lab; borrowed test devices; cloud device farm. | QA lead | Beta | Open |
| `OQ-013` | Verify save atomicity on low-storage and forced-kill mobile scenarios. | Save corruption is a P0 risk on mobile. | Device fault injection; platform storage tests; backup recovery drill. | Technical lead / QA lead | Beta | Open |
| `OQ-014` | Verify Windows gamepad navigation and Steam overlay/focus behaviour. | Gamepad parity is claimed but not yet tested. | Xbox-compatible gamepad test; Steam Deck check; keyboard-only fallback. | QA lead | Beta | Open |
| `OQ-015` | Decide whether a paid expansion (two new books) is funded after launch. | Not required for launch; affects long-term roadmap and asset plan. | No expansion; B9-B10 expansion after evidence; free epilogue patch. | Product owner | Launch plus 60 days | Open |

### 18.4 Risk Register (`RSK`)

| RSK ID | Risk | Category | Likelihood | Impact | Early warning | Mitigation / response | Owner | Status |
|---|---|---|---|---|---|---|---|---|
| `RSK-001` | Bindery prep feels like a chore disconnected from the world. | Design | Medium | High | Testers sigh, rush merges, or cannot say why a page matters; time-in-press exceeds 3 minutes. | Prototype one book first; show page art and world preview on each Contents Card slot; keep productive folds 6-10 and enter the world immediately after binding. If testers still disconnect, shorten presses or add a "story hint" preview. | Game designer | Active |
| `RSK-002` | Story Weave is too obvious, so the second stage feels like a tap-to-continue button. | Design | Medium | Medium | Testers solve every gate first try and describe the gate as "just match the picture". | Each gate clue comes from scene state plus dialogue, not the page icon alone; gate C orders two pages; later books use less direct wording. Test comprehension; add one decoy page arrangement if trivial. | Game designer | Active |
| `RSK-003` | Difficulty spikes in Books 5-8 because of decoys and 12-slot pressure. | Design | Medium | High | First-try completion drops below 50%, hint use triples, jam frequency above 1 per book. | Cap decoys at 3-4, keep par 6-10 folds, use relief Books 4 and 6, validate each recipe with the solver, and run Book 5-8 playtests before lock. | Level designer | Active |
| `RSK-004` | Tutorial is too thin for a two-stage loop. | Onboarding | Medium | High | Fewer than 4/5 testers can explain how a merged page changes the world after Book 1. | 12-step learn-by-doing tutorial with one idea per step; wrong input gets a nudge; test in standard, sound-off and reduced-motion modes; rewrite any step that fails. | UX designer | Active |
| `RSK-005` | Eight distinct four-layer worlds exceed the art budget or schedule. | Production | High | High | Layer count per world slips above 4; external art quote exceeds 35% of budget; more than 2 weeks per world. | Reuse the stage rig, lighting rules and particle families; one active world loaded at a time; template each layer set; cut optional parallax before cutting worlds; keep a 10% art contingency. | Art director / producer | Active |
| `RSK-006` | Low-end mobile devices miss memory or frame budgets with layered worlds. | Performance | Medium | High | Low-end test device exceeds 350 MB or drops below 30 FPS in a world. | Limit atlases to 2048², four layers per world, one foreground particle system, no full-screen post-processing; stream active world only; profile at vertical slice; reduce layer resolution before reducing content. | Technical lead | Active |
| `RSK-007` | Reading load or translated text overflow makes the story hard for younger players. | Accessibility / Localization | Medium | Medium | Younger testers skip dialogue or ask an adult to read; pseudo-localization clips buttons. | Two short lines per beat, age-8 reading level, 150% text mode, 40% expansion allowance, read-aloud optional in test; shorten or re-record any beat above 12 words per line. | Narrative designer / UX | Active |
| `RSK-008` | Hint or solver disagrees with the live Press state and gives a wrong hint. | Technical / Design | Low | High | Tester follows a hint and receives an invalid-action response. | Hints are computed by the same deterministic `HintSolver` used by validator tests; re-run hint replay on every recipe change; never author hints by hand. | Technical lead | Active |
| `RSK-009` | Save loss or corruption on interruption, low storage or forced kill. | Technical / Save | Low | High | Any save failure event, backup fallback, or tester progress loss. | Atomic write to temp then replace, one `.bak`, versioned schema, debounce and save on pause/action; fault-injection tests kill mid-write, fill storage, corrupt main and restore backup. | Technical lead | Active |
| `RSK-010` | Accessibility modes are incomplete on one input or motion path. | Accessibility | Medium | High | Keyboard-only, sound-off or reduced-motion playthrough gets stuck; contrast tool flags a token pair. | Build accessibility into prefabs and animation rows; run full keyboard, gamepad, sound-off and reduced-motion passes; fix P1 defects before beta. | Accessibility lead | Active |
| `RSK-011` | Authored content is unsolvable, par is mislabelled or star boundary is unreachable. | Content / QA | Low | High | `verify_books.py` fails on a book; solver needs more folds than par; jam occurs on canonical plan. | JSON schema validation, BFS solver with canonical plan, par check, slot-capacity and weave-order checks run in CI on every content change; no manual exceptions. | Level designer / QA | Active |
| `RSK-012` | Scope and schedule overrun because eight worlds, 100 tests and store work run in parallel. | Production | Medium | High | Any milestone slips more than 2 weeks; prototype incomplete after 4 weeks; art or audio late. | Vertical slice of Books 1-2 before producing Books 3-8; cut list ready (optional trinkets, epilogue extra art, two store key arts); re-estimate monthly; escalate to product owner at >2 week slip. | Producer | Active |
| `RSK-013` | Store rejection, age-rating mismatch or trademark conflict delays launch. | Legal / Release | Low | Medium | Policy review finds a missing declaration; trademark search flags a similar mark. | Policy register with owners and review dates; conservative child-safe content; name clearance before store asset lock; no external links or data collection; privacy declarations "no data collected". | Release manager / legal | Active |
| `RSK-014` | Narrative or character continuity breaks across eight worlds and hub cameos. | Narrative | Medium | Medium | A rescued character appears before their book, a mystery box is not paid off, or an ending line contradicts a beat. | Story bible table with IDs, beat location and state flag; narrative QA test per chapter; every chapter mystery planted, recalled and answered in `narrative.md`. | Narrative designer | Active |
| `RSK-015` | A no-fail, no-timer design feels too low-stakes for some buyers. | Product / Design | Low | Medium | Review or playtest feedback says "pretty but no challenge". | Keep slot planning and par stars as mastery signals; surface 3★ Perfect Binding honestly; optional Expert Book 7-8 puzzles; do not add timers or fail states without a new DEC and ethics review. | Game designer | Active |

### 18.5 Policy Register (`POL`)

| POL ID | Platform | Rule | Source URL | Date checked | Conservative value used | Owner | Next review date |
|---|---|---|---|---|---|---|---|
| `POL-001` | Google Play | Current target API level, minimum Android support and 64-bit requirement for new apps. | https://support.google.com/googleplay/android-developer/answer/11926878 | 2026-12-30 | Android 9+ (API 28) minimum; target the current required API level at submission; ship ARM64. Verify current platform policy before submission. | Release manager | 2027-03-30 |
| `POL-002` | Google Play | Data safety declaration must accurately describe collection, sharing and security. | https://support.google.com/googleplay/android-developer/answer/10787469 | 2026-12-30 | Declare no data collected or shared; no network permission; local save only. Verify current platform policy. | Release manager | 2027-03-30 |
| `POL-003` | Google Play | Families policy applies if the app targets or appeals to children; ads and SDK requirements are stricter. | https://support.google.com/googleplay/android-developer/answer/9893335 | 2026-12-30 | Treat as child-directed; no ads, IAP, social features, external links or data collection. Verify current platform policy. | Release manager | 2027-03-30 |
| `POL-004` | Google Play | Content rating via the IARC questionnaire; rating and descriptors must match content. | https://support.google.com/googleplay/android-developer/answer/9859655 | 2026-12-30 | Complete IARC questionnaire honestly; expect Everyone / PEGI 7-equivalent with mild fantasy peril; verify final rating at submission. | Release manager | 2027-03-30 |
| `POL-005` | Google Play | Paid app pricing and regional price tiers. | https://support.google.com/googleplay/android-developer/answer/6334373 | 2026-12-30 | One-time paid app at USD 7.99-equivalent; store sets local prices; no in-app purchases. Verify current platform policy. | Product owner | 2027-03-30 |
| `POL-006` | Apple App Store | Current Xcode/SDK requirement, minimum iOS version and review guidelines. | https://developer.apple.com/app-store/review/guidelines/ | 2026-12-30 | iOS 15+ minimum; build with current required public SDK at submission; no private APIs. Verify current platform policy. | Release manager | 2027-03-30 |
| `POL-007` | Apple App Store | App privacy details ("nutrition label") must declare data collection and tracking. | https://developer.apple.com/app-store/app-privacy-details/ | 2026-12-30 | Declare "Data Not Collected"; no tracking, no third-party SDKs, no account. Verify current platform policy. | Release manager | 2027-03-30 |
| `POL-008` | Apple App Store | Age rating and content descriptions must follow the current rating questionnaire. | https://developer.apple.com/help/app-store-connect/manage-app-information/set-an-age-rating | 2026-12-30 | Expect 4+ or 7+ depending on current questionnaire; declare mild fantasy peril; no unrestricted web access. Verify current platform policy. | Release manager | 2027-03-30 |
| `POL-009` | Apple App Store | Paid app pricing and price tiers. | https://developer.apple.com/help/app-store-connect/manage-app-pricing/ | 2026-12-30 | One-time paid app at USD 7.99-equivalent; no IAP. Verify current platform policy. | Product owner | 2027-03-30 |
| `POL-010` | Steam | Store page assets, capsule sizes and coming-soon page requirements. | https://partner.steamgames.com/doc/store/page | 2026-12-30 | Prepare header 920×430, small 462×174, main 1232×706, vertical 748×896, library capsule 600×900, library hero 3840×1240 and at least 5 real 1920×1080 screenshots. Verify current platform policy. | Release manager | 2027-03-30 |
| `POL-011` | Steam | Content survey and mature-content disclosure. | https://partner.steamgames.com/doc/store/rating | 2026-12-30 | Disclose mild fantasy peril; no mature content, no gambling, no purchases in game. Verify current platform policy. | Release manager | 2027-03-30 |
| `POL-012` | IARC / PEGI / ESRB | Age-rating questionnaire and content descriptors for a child-friendly fantasy game. | https://www.iarc.cc/ | 2026-12-30 | Honest questionnaire; target Everyone/PEGI 7 with mild fantasy peril; no scary imagery, violence, language, ads or purchases. Verify current platform policy. | Release manager | 2027-03-30 |
| `POL-013` | United States | COPPA obligations if personal information is collected from children under 13. | https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa | 2026-12-30 | Collect no personal information; no accounts, ads, analytics, external links or UGC. Verify with legal counsel. | Legal reviewer | 2027-03-30 |
| `POL-014` | EU / California | GDPR and CCPA/CPRA duties for personal data. | https://commission.europa.eu/law/law-topic/data-protection_en | 2026-12-30 | No developer-operated personal data collection or processing; local save stays on device; privacy policy states contact and deletion-by-uninstall path. Verify with legal counsel. | Legal reviewer | 2027-03-30 |

### 18.6 Requirements (`REQ`)

| REQ ID | Statement | Area | Priority | Source | Acceptance criterion | Verification method | Test IDs | Status |
|---|---|---|---|---|---|---|---|---|
| `REQ-001` | The Binding Press shall merge two tray leaves only when Story Thread and tier are identical, producing one leaf at tier + 1 (maximum tier 3). | Mechanics | P0 | `mechanics.md` §3.1 | Matching pair produces exactly one tier+1 leaf and removes both inputs; mismatched pair changes no state and plays the soft `invalid` feedback. | Automated domain test + manual play | TC-GP-001;TC-GP-002;TC-GP-003 | Specified |
| `REQ-002` | Every core action shall be operable by touch, mouse/keyboard and gamepad through an input-intent layer. | Mechanics / Input | P0 | `mechanics.md` §2 | All 17 controls in `CTRL-01..CTRL-17` complete the same book on all three input modes with no pointer-only action. | Manual parity pass on 3 inputs | TC-GP-004;TC-PLT-001;TC-A11Y-007 | Specified |
| `REQ-003` | The player shall be able to draw the top leaf, shelve any tray leaf to the bottom of the Quire Stack, and undo actions freely before the book opens. | Mechanics | P0 | `mechanics.md` §3.2–3.3 | Draw/shelve/undo each restore the documented prior state; undo recomputes fold count; undo is unlimited during the press. | Automated state-transition tests | TC-GP-004;TC-GP-005 | Specified |
| `REQ-004` | A tray leaf shall bind only into a matching empty Contents Card slot; binding all four slots shall open the book. | Mechanics | P0 | `mechanics.md` §3.4 | Exact thread+tier match fills one slot and removes the leaf; completion plays the Book Opens sequence and enables Enter World. | Automated + manual | TC-GP-007;TC-GP-008 | Specified |
| `REQ-005` | A Press Jam shall be detected exactly and shall always offer free recovery without losing story progress. | Mechanics / Recovery | P0 | `mechanics.md` §3.6 | Jam is raised only when tray is full, stack empty, no pair exists, no bindable page exists and the card is incomplete; Rewind and Reset restore a playable state. | Automated decision table + manual | TC-GP-009 | Specified |
| `REQ-006` | Book stars shall follow the fixed formula: 3 stars when folds ≤ par, 2 stars when folds ≤ par + 2, otherwise 1 star; stars never gate story progression. | Mechanics / Progression | P1 | `mechanics.md` §3.5 | Boundary tests at par-1, par, par+1, par+2 and par+3 return 3/3/2/2/1 stars; the next book unlocks with 1 star. | Automated boundary test | TC-GP-010;TC-DAT-003;TC-PRG-004 | Specified |
| `REQ-007` | The Story Weave shall accept only the authored page order, shall reject wrong orders without consuming pages, and shall give a context clue on rejection. | Mechanics | P0 | `mechanics.md` §3.7 | Correct order solves the gate and consumes its pages; a wrong order leaves all pages in the satchel and shows the gate clue. | Automated + manual | TC-GP-011;TC-GP-012 | Specified |
| `REQ-008` | Noah shall walk to tapped ground points and interact with a Silence tear or Keepsake Note only inside the authored interaction range. | Mechanics / Exploration | P1 | `mechanics.md` §3.8 | Point-to-walk reaches every authored hotspot on all 8 worlds; interaction prompt appears at ≤160 px and the action fires only on confirm. | Manual + automated path check | TC-GP-013 | Specified |
| `REQ-009` | The game shall contain no hard fail state, no life or energy system and no lost-progress timer; every book shall end at a clear stopping point. | Ethics / Session | P0 | `mechanics.md` §3.9; ethics rules 7–8 | No state can reduce Lamplight, stars, unlocks or story progress; every Book Restored screen offers Return to Shop and Save confirmation. | Code review + manual | TC-GP-009;TC-ETH-002;TC-NAV-004 | Specified |
| `REQ-010` | The tutorial shall teach draw, merge, bind, walk, interact and weave one idea at a time and shall be skippable and replayable. | Onboarding | P0 | `mechanics.md` §6 | 12 tutorial steps `TUT-001..TUT-012` trigger once; Skip is available in `SCR-BIND-03`; Replay Tutorial works from Settings. | Manual tutorial matrix | TC-TUT-001;TC-TUT-002;TC-TUT-003;TC-TUT-004;TC-TUT-005 | Specified |
| `REQ-011` | Launch content shall contain 4 chapters, 8 books, 24 crafted story pages and 28 story beats with the exact IDs in `data/books.json` and `narrative.md`. | Content | P0 | `levels.md` §1; `narrative.md` | Validator reports 8 books, 4 chapters, 32 recipe pages, 24 story beats; no duplicate or missing IDs. | Automated content validation | TC-DAT-001;TC-DAT-002;TC-DAT-004;TC-PRG-001 | Specified |
| `REQ-012` | Every story beat shall be at most two short lines, skippable and replayable; the finale shall offer three prewritten last lines with no free-text input. | Narrative | P1 | `narrative.md` §4–6 | Each delivery row is ≤2 lines and has Skip; ending choice stores one of `ENDING-01..03` and changes only the epilogue line and bookplate. | Content review + manual | TC-ETH-003;TC-GP-014;TC-DAT-004;TC-UI-008 | Specified |
| `REQ-013` | Lamplight shall be granted deterministically and spent only on the five cosmetic shop restorations at the authored prices; no other currency shall exist. | Economy | P1 | `economy.md` §1–4 | Ledger balances match the balance table for every prefix of the 8-book sequence; purchases are idempotent and never reduce below zero. | Automated ledger simulation + manual | TC-PRG-002;TC-PRG-003;TC-PRG-005;TC-PRG-006 | Specified |
| `REQ-014` | Books and chapters shall unlock in the fixed sequence; the Blank Book shall remain visibly locked until all seven prior books are restored. | Progression | P1 | `economy.md` §3 | Only Book 1 is available at new game; each restored book unlocks the next; the Blank Book accepts input only when Books 1–7 are restored. | Automated + manual | TC-PRG-001;TC-PRG-004 | Specified |
| `REQ-015` | A free, unlimited hint shall always name and highlight a valid next action for the current Press or Weave state. | Hints / Accessibility | P0 | `mechanics.md` §7 | Replaying each hint from its solver returns a legal action or a recommended undo; no hint requires a purchase or ad. | Automated solver test + manual | TC-GP-006;TC-ETH-004 | Specified |
| `REQ-016` | Each world shall contain exactly one optional Keepsake Note that grants +1 Lamplight and is recorded in the Collection screen. | Collection | P2 | `economy.md` §2; `mechanics.md` §3.8 | Each of `KEEP-01..KEEP-08` can be collected once; re-entering a restored world does not grant it twice. | Automated + manual | TC-GP-013;TC-PRG-005 | Specified |
| `REQ-017` | Progress shall be saved locally using versioned, atomic writes with a backup copy and corruption recovery, without an account or network. | Save | P0 | `technical-plan.md` §3 | Save file contains the documented fields and schema version; interrupted write leaves a valid main or backup; corrupt main falls back to backup with a clear message. | Automated save tests + device tests | TC-SAV-001;TC-SAV-002;TC-SAV-003;TC-SAV-004;TC-SAV-005;TC-SAV-006;TC-SAV-007 | Specified |
| `REQ-018` | The game shall be fully playable offline with no server dependency and no network permission requirement. | Platform | P0 | `technical-plan.md` §6 | Fresh install completes Books 1–8 in airplane mode; Android manifest requests no internet permission. | Manual offline pass + manifest check | TC-PLT-002;TC-PLT-005 | Specified |
| `REQ-019` | Normal text contrast shall be at least 4.5:1, essential UI at least 3:1, and colour shall never be the only carrier of thread, tier or state meaning. | Accessibility | P0 | `accessibility-localization.md` §1 | Every token pair passes contrast; protanopia, deuteranopia and tritanopia simulations preserve glyph, notch, icon or pattern distinction. | Contrast script + simulation review | TC-A11Y-001;TC-A11Y-002;TC-A11Y-003;TC-ART-003 | Specified |
| `REQ-020` | A reduced-motion mode shall remove shake, parallax, zoom, bounce and flashing glow while preserving state clarity, and no sequence shall exceed 3 flashes per second. | Accessibility | P0 | `accessibility-localization.md` §1 | Reduced-motion playthrough complete; all 159 animation rows have an alternative; frame review finds zero flashes above 3 per second and no full-screen white flash. | Manual mode pass + frame review | TC-A11Y-004;TC-A11Y-005;TC-ANI-006 | Specified |
| `REQ-021` | The entire game shall be completable with sound off; every critical audio cue shall have a visual, text or haptic substitute. | Accessibility | P0 | `accessibility-localization.md` §1 | Sound-off playthrough completes Books 1–8; every critical cue in the sound-off column produces visible confirmation. | Full sound-off playthrough | TC-A11Y-006;TC-AUD-006 | Specified |
| `REQ-022` | The UI shall support 150% text, screen-reader labels and logical focus order, full keyboard/gamepad navigation and 48 dp minimum touch targets. | Accessibility | P0 | `accessibility-localization.md` §1 | All screens pass at 100% and 150% text without clipping; keyboard/gamepad-only traversal completes the game; every interactive bound measures ≥48 dp. | Manual + layout/automation checks | TC-A11Y-007;TC-A11Y-008;TC-A11Y-009;TC-A11Y-010;TC-UI-009 | Specified |
| `REQ-023` | All player-facing text shall use localization string keys; launch language is English, with 30-40% expansion capacity and no text baked into generated images. | Localization | P1 | `accessibility-localization.md` §2 | No UI/story text is baked into art; pseudo-localization at 140% length does not clip or hide any action. | Key audit + pseudo-localization pass | TC-LOC-001;TC-LOC-002;TC-LOC-003 | Specified |
| `REQ-024` | The build shall meet the performance budgets in `technical-plan.md` §5: 60 FPS target, never below 30 FPS, memory, load, build-size, GC and 30-minute soak limits. | Performance | P1 | `technical-plan.md` §5 | Each platform row passes on its representative device class; 30-minute soak shows no leak, stable FPS and no forced memory kill. | Device benchmark + soak | TC-PRF-001;TC-PRF-002;TC-PRF-003;TC-PRF-004;TC-PRF-005 | Specified |
| `REQ-025` | All 21 screens and popups in `screens-and-ui.md` shall be reachable with the specified back behaviour, rapid-tap debounce and pause on focus loss. | UI / Navigation | P1 | `screens-and-ui.md` §1–3 | Every screen opens from its parent and returns correctly; back closes the top popup then returns; buttons debounce ≥300 ms; focus loss pauses and saves. | Manual navigation matrix | TC-UI-001;TC-UI-002;TC-UI-003;TC-UI-004;TC-UI-005;TC-UI-006;TC-UI-007;TC-UI-008;TC-UI-010;TC-NAV-001;TC-NAV-002;TC-NAV-003;TC-NAV-004;TC-NAV-005 | Specified |
| `REQ-026` | Final visuals shall follow the 2.5D look system: top-left 45° light, 4 px ink outline, soft bevels, layered depth and at least far/mid/near/foreground layers for the hub and every world. | Art | P1 | `art-assets.md` §2–4 | All 205 base visual assets match palette and depth tokens; hub and 8 worlds each have 4 distinct layer assets in the asset register. | Art review + asset audit | TC-ART-001;TC-ART-002;TC-ANI-001 | Specified |
| `REQ-027` | Every animation ID shall have trigger, duration, interrupt rule, reduced-motion alternative and sound pairing; every button shall have idle, press, release and focus/disabled states. | Animation | P1 | `animation-audio.md` §2 | Every `ANM-*` row has all fields; pressing any button starts feedback within 100 ms; reduced-motion version verified for every row. | Manual + animation audit | TC-ANI-002;TC-ANI-003;TC-ANI-004;TC-ANI-005;TC-ANI-006 | Specified |
| `REQ-028` | All audio and haptics shall follow the specified mixer, loudness, variant, pitch, ducking and toggle rules; haptics are never the only feedback. | Audio | P1 | `animation-audio.md` §3–5 | Master output near -16 LUFS integrated and peaks below -1 dBTP; repeated sounds use 3 variants with 2-4% pitch variation; haptics toggle works independently. | Audio measurement + device test | TC-AUD-001;TC-AUD-002;TC-AUD-003;TC-AUD-004;TC-AUD-005;TC-ETH-004 | Specified |
| `REQ-029` | Every authored book shall pass schema validation, deterministic merge-solve replay, par-fold check, slot-capacity check, weave-solution check and star-boundary check before build. | Content pipeline | P0 | `levels.md` §3–5 | `tools/verify_books.py` exits PASS for all 8 books and reports the canonical plan, page set and weave order. | Automated CI validator | TC-DAT-001;TC-DAT-002;TC-DAT-003;TC-DAT-005 | Specified |
| `REQ-030` | The product shall contain no ads, IAP, subscriptions, loot boxes, timers, streak pressure, notifications, third-party SDKs or runtime analytics. | Business model / Ethics | P0 | `profile.md`; `DEC-008` | Store build manifest contains no ad, purchase, notification or analytics SDK; no UI route offers a purchase; no timer gates content. | Manifest/code audit + manual | TC-ETH-001;TC-REL-003;TC-PLT-005 | Specified |
| `REQ-031` | The game shall collect no personal data, expose no external links or free-text input, and meet child-directed privacy and safety requirements. | Privacy / Child safety | P0 | `release-legal.md` §5 | Data inventory lists local save only; APK/entitlements request no contacts, location, microphone, camera, ads ID or network; no UGC or external link exists in build. | Privacy review + manifest audit | TC-REL-001;TC-REL-002;TC-REL-004;TC-ETH-005 | Specified |
| `REQ-032` | Store listings, age ratings, licences, support path and release checklists shall be complete for Android, iOS and Steam before submission. | Release | P1 | `release-legal.md` §1–6 | Each platform row has icon, screenshots, copy, rating questionnaire, privacy declaration, policy review date and named owner; licence register covers every third-party item. | Submission readiness review | TC-REL-001;TC-REL-002;TC-REL-003;TC-REL-004;TC-REL-005;TC-PLT-003;TC-PLT-004 | Specified |

### 18.7 Reward map index (`DM`)

25 rows `DM-001..DM-025`; full table, triggers, timings, needs and reduced-motion versions live in `reward-map.md` §2.

| DM ID | Moment | Level | Colour step |
|---|---|---|---|
| `DM-001` | Leaf picked up | 1 | N/A |
| `DM-002` | Legal tier-2 merge | 2 | 1 |
| `DM-003` | Tier-3 merge | 2 | 2 |
| `DM-004` | Press Streak ×2 | 2 | 2 |
| `DM-005` | Press Streak ×3 | 3 | 3 |
| `DM-006` | Page bound to Contents Card | 2 | 4 |
| `DM-007` | Contents Card complete | 3 | 4 |
| `DM-008` | Book opens | 4 | 4 |
| `DM-009` | Enter the world | 3 | 3 |
| `DM-010` | Silence tear opens | 2 | 3 |
| `DM-011` | Page placed in a Weave frame | 2 | 1 |
| `DM-012` | Story Weave gate solved | 3 | 4 |
| `DM-013` | World segment restored | 4 | 5 |
| `DM-014` | Heart Page rises | 4 | 5 |
| `DM-015` | World fully restored | 5 | 6 |
| `DM-016` | Book Restored screen | 4 | 4 |
| `DM-017` | Stars revealed | 3 | 3 |
| `DM-018` | Lamplight count-up | 2 | 2 |
| `DM-019` | Perfect Binding banner | 4 | 5 |
| `DM-020` | Shop room restored | 5 | 6 |
| `DM-021` | Keepsake found | 3 | 3 |
| `DM-022` | Chapter ribbon complete | 5 | 5 |
| `DM-023` | Hint revealed | 1 | N/A |
| `DM-024` | Gentle retry comfort | 1 | N/A |
| `DM-025` | Last line confirmed / finale bookplate | 6 | 6 |

### 18.8 Traceability summary

`registers/traceability.csv` has **870 rows**. Entity types:

| Entity type | Rows |
|---|---|
| animation | 159 |
| asset | 206 |
| book | 8 |
| chapter | 4 |
| character | 12 |
| control | 17 |
| currency | 2 |
| ending | 3 |
| ethics | 34 |
| haptic | 6 |
| keepsake | 8 |
| mechanic | 6 |
| music | 22 |
| object | 17 |
| page | 32 |
| policy | 14 |
| requirement | 32 |
| reward | 25 |
| room | 5 |
| screen | 21 |
| sfx | 53 |
| story_beat | 28 |
| system | 16 |
| test | 100 |
| trinket | 4 |
| tutorial_step | 12 |
| weave_gate | 24 |

Every requirement row resolves to tests and entities; every one of the 100 tests has a traceability row; every one of the 206 assets, 159 animations, 53 SFX bases, 22 music tracks, 6 haptics, 21 screens, 8 books, 32 pages, 24 gates, 28 story beats, 25 rewards, 14 policies and 34 ethics rows is represented. Full file: `registers/traceability.csv`.

### 18.9 Deliverable manifest summary

**37 deliverables: 32 Written, 5 N/A — reason, 0 Planned/Blocked.** N/A files: `simulation.md`, `ai-procedural.md`, `monetization.md`, `retention.md`, `analytics-privacy.md` (reasons recorded in `deliverable-manifest.md` and §3). Additional written data/tooling: `data/books.json`, `data/asset-register.csv`, `data/spec.json`, `tools/*.py`, `README.md`.

## 19. Final self-check

- [x] Output root `.docs/gameplan/` recorded in `PROGRESS.md`; no save-location question asked.
- [x] Gates are completed in at most three checkpoints and in one-go mode: no `continue` wait was made; prototype testing is `HOLD — awaiting prototype test results`, not claimed PASS.
- [x] Every Deliverable Manifest item is `Written` or `N/A — reason`; every active module has its file; no N/A file exists.
- [x] Required design files exist and are non-empty: `profile.md`, `module-activation.md`, `mechanics.md`, `screens-and-ui.md`, `levels.md`, `narrative.md`, `economy.md`, `reward-map.md`, `ethics-audit.md`, `art-assets.md`, `animation-audio.md`, `technical-plan.md`, `accessibility-localization.md`, `release-legal.md`, `test-notes.md`, `asset-engine.md`, `reuse-register.csv`, `data/books.json`, `data/asset-register.csv`, `data/spec.json`, all eight registers, `GAME-DESIGN.md`, `PROGRESS.md`.
- [x] All registers current: 32 REQ, 22 ASM, 22 DEC, 15 OQ, 15 RSK, 14 POL, 34 ETH, 100 TC, 25 DM, 25 reuse; traceability 870 rows.
- [x] Ethics Audit has no open FIX: 34 PASS; `EQ-01..EQ-21` covered; Thank You Test recorded.
- [x] `asset-engine.md` exists for Standard and reports PASS — zero missing prompts (427 generated + 9 source-only); prompt check failures 0; `TEMP-ASSET` 0 in pack.
- [x] `GAME-DESIGN.md` is the complete current master document with document control, sections, register snapshots, traceability summary, manifest summary and this self-check.
- [x] No ID/number drift: `tools/validate_package.py` PASS; regenerate docs via the `tools/build_*.py` scripts if any source changes.
- [x] No fabricated result: verify_books PASS and 10,000-run economy simulator PASS are actual local runs; build/device/playtest/legal/store results are `HOLD`.

## 20. Handoff and next actions

**Design and implementation plan status:** complete at design level. **Output path:** `C:\Work\Game-dev\bookstore-merge\.docs\gameplan\`. **Repository:** published at `https://github.com/WaterWheelSite/bookstore-merge` (public, `main`; `DEC-022`).

| Priority | Next action | Owner | Depends on |
|---|---|---|---|
| 1 | Confirm `OQ-001` preset/model, `OQ-002` platforms, `OQ-003` age band, `OQ-011` price | Product owner | This delivery |
| 2 | Pin Unity LTS/packages (`OQ-005`), bootstrap project, implement `BookstoreMerge.Domain` Press/Weave/ledger/save with EditMode tests first | Technical lead | OQ-001/002/005 |
| 3 | Build one-book greybox prototype (Book 1) using `TEMP-ASSET` placeholders; run `TC-DAT-*`, `TC-GP-*`, tutorial and save checks | Unity dev + QA lead | Action 2 |
| 4 | Recruit 5 target players with guardian consent (`OQ-004`), run Gate 4 protocol, record real outcome; revise and retest if thresholds fail | Producer + QA lead | Action 3 |
| 5 | Choose art/audio sourcing (`OQ-008`), produce Books 1-2 assets and audio from `asset-engine.md`, log provenance; build vertical slice | Art director + audio designer + producer | Action 1, 2 |
| 6 | Complete Books 3-8 content, run content/accessibility/performance/beta rounds, store assets/trailer capture, policy/trademark/legal review, soft launch, launch | Whole team + legal | Actions 3-5 |

No further `continue` is needed unless the user requests changes. The next move is the product-owner confirmation and Unity bootstrap.
