# Mechanics and Interaction

Owns player action, rules, state transitions, controls, objects, tutorial, hints and recovery. Level curve and authored book data live in `levels.md`; feedback timings live in `references/game-feel-and-reward.md` and `reward-map.md`; measurable accessibility rules live in `accessibility-localization.md`.

## 1. Core loop and play layers

### 1.1 Core loop

**Intention:** "This book is missing four pages. I can make the pages it needs and put the story back together."

**Loop:** Choose a damaged book (`SCR-HUB-02`) → read the Contents Card and world preview (`SCR-BIND-02`) → draw, merge, shelve and bind loose leaves at the Binding Press (`SCR-BIND-01`) → book opens (`ANM-BIND-013`) → walk Noah through the 2.5D diorama (`SCR-WORLD-01`) → open a Silence tear and place the crafted pages in the right order (`SCR-WORLD-02`) → the world heals and recolours (`ANM-WORLD-008`) → final Heart Page restores the world (`ANM-WORLD-010`) → Book Restored (`SCR-RESULT-01`) grants stars and Lamplight → return to the shop to unlock the next book or restore a room (`SCR-HUB-01`).

```mermaid
flowchart LR
  A[Shop hub: choose book] --> B[Read Contents Card]
  B --> C[Binding Press: draw, merge, bind]
  C -->|Press Jam| D[Rewind or reset]
  D --> C
  C -->|4 pages bound| E[Book opens: enter diorama]
  E --> F[Walk to Silence tear]
  F --> G[Story Weave: place pages]
  G -->|wrong order| H[Context clue; pages kept]
  H --> G
  G -->|solved| I[World heals; next tear]
  I -->|3rd gate solved| J[Heart Page: world restored]
  J --> K[Book Restored: stars + Lamplight]
  K --> A
```

### 1.2 Play layers

| Layer | Time scale | Goal | Core action | Feedback / reward | Needs served | Psych rationale and evidence strength |
|---|---|---|---|---|---|---|
| Micro | 0.1-3 s | Feel a tactile fold and see cause and effect | Pick, drag, merge, bind a leaf | Ladder 1-2 feedback, rising merge pitch within a Press Streak, tier-up animation | Competence | Clear immediate cause and effect; self-efficacy through small mastered steps (Limited / Heuristic) |
| Book / level | 10-14 min | Complete one book and restore its world | Bind 4 pages, solve 3 Story Weaves | Ladder 3-5 rewards, world recolour, stars, 3 Lamplight | Competence, curiosity, completion | Goal gradient (visible Contents Card), insight "aha", peak-end payoff (Limited / Heuristic) |
| Session | 12-18 min | Restore one book and make one shop change | Two-book session maximum plus hub moment | Clean Book Restored summary; shop save; next-book preview | Calm, ownership | Natural stopping point and closure; no timer or streak pressure (Heuristic) |
| Daily | 1 day | N/A — no daily system exists (`DEC-017`) | N/A | N/A | N/A | No return mechanic is used; the player chooses when to continue (Heuristic) |
| Long-term | 4-8 hours, weeks | Restore all 8 books, the shop and the Keepsake collection | Complete chapters, spend Lamplight, choose the final line | Shelf fills, rooms open, Storykeeper bookplate, epilogue | Completion, autonomy, relatedness | Ownership and narrative transportation across a visible library (Heuristic) |

### 1.3 Loop timings

- **Second-by-second:** hold or select leaf (`<80 ms` press response) → drag with 16 px threshold → valid match highlights target (`within 100 ms`) → drop snaps, two leaves fold into one, tier-up pop (`260 ms` for tier 1→2, `360 ms` for tier 2→3).
- **Minute-by-minute:** a 10-12 fragment recipe takes 8-18 draw actions, 6-10 productive merges and 4 bind actions; productive press time target is 60-120 s, with reading and page inspection up to 3 minutes in the first book.
- **Session loop:** Hub entry (saved) → one book (10-14 min) → Book Restored → optional room/collection moment (2-4 min) → Hub. The Hub always offers a visible Continue and a clean exit.

## 2. Controls

| Control ID | Action | Touch input | Mouse / keyboard / controller equivalent | Tolerance | Feedback | Edge case |
|---|---|---|---|---|---|---|
| `CTRL-01` | Select or drag a tray leaf | Tap to select; drag to move | Left-click / drag; focus + Enter, cursor + drag; stick/d-pad moves cursor, A/Enter picks up and drops | Hit box 96×96 px at 1080p; drag threshold 16 px; snap radius 44 px | `ANM-BIND-004` pick, `ANM-BIND-005` drag, `SFX-BIND-001`/`002`, `HAP-001` pick | Drop outside a valid target returns leaf to origin with `ANM-BIND-012`; no state change |
| `CTRL-02` | Draw top leaf from Quire Stack | Tap the stack top | Click stack / `Space` or `Enter`; gamepad A | Stack hit 140×140 px | `ANM-BIND-011` draw, `SFX-BIND-003` | Empty stack: soft `SFX-BIND-009`-style nudge `ANM-BIND-002`, no error dialog |
| `CTRL-03` | Merge two matching tray leaves | Drag one leaf onto another | Drag onto leaf; select first, move to second, confirm; gamepad cursor + A | Snap radius 48 px; matching leaves pulse within 100 ms | `ANM-BIND-007`/`008`, `SFX-BIND-005`/`006`, `HAP-002` | Mismatched thread or tier: `ANM-BIND-012`, `SFX-BIND-008`, leaf returns; no penalty |
| `CTRL-04` | Bind a page to the Contents Card | Drag leaf to a matching empty slot | Drag to slot; select leaf then select slot; gamepad cursor + A | Slot hit 120×140 px; snap radius 52 px | `ANM-BIND-009`, `SFX-BIND-007`, `HAP-003` | Wrong slot: slot waves gently and shows its required glyph + notches; leaf stays in tray |
| `CTRL-05` | Shelve a tray leaf | Drag leaf to Quire Stack, or select leaf and tap Shelve | Drag to stack; `S`; gamepad X | Same drag threshold; Shelve button 64 dp | `ANM-BIND-010`, `SFX-BIND-004` | Shelf only from tray to bottom of stack; empty tray no-op; one shelve per press |
| `CTRL-06` | Undo last action | Tap Undo | `Ctrl+Z` or `Z`; gamepad Y | Debounce 120 ms; hold repeats after 500 ms | Reverse of last `ANM-BIND-*`, `SFX-BIND-011` | Nothing to undo: button disabled; undo during a resolving merge is queued and applied after the 260-360 ms resolve |
| `CTRL-07` | Reset book press | Hold Reset 1.2 s, then confirm | Hold `R` 1.2 s or click Reset + confirm popup; gamepad X hold | Hold 1200 ms; popup confirm/cancel | `SFX-UI-011`, confirmation `SCR-SYS-05` | Cancel keeps exact state; reset returns tray, stack and card to starting state |
| `CTRL-08` | Request a hint | Tap Hint | Click Hint; `H`; gamepad LB | Debounce 250 ms | `ANM-BIND-003` highlight on target, `ANM-WORLD-014` for weave, `SFX-UI-012` | Repeating hint on same state repeats the same legal action; if state is jammed, points to Undo first |
| `CTRL-09` | Move Noah | Tap ground or use on-screen left/right pad | Click ground; `A`/`D` or `←`/`→`; left stick | Drag-free point-to-walk; tap target tolerance 48 px; walk speed 120 px/s | `ANM-CHAR-001` walk/idle, `SFX-WORLD-001` footstep variants | Tap outside walkable ground clamps to nearest allowed segment; Noah never leaves camera bounds |
| `CTRL-10` | Interact with tear or Keepsake | Tap hotspot when close | Click hotspot; `E` or `Enter`; gamepad A | Range 160 px; prompt appears at ≤160 px | `ANM-WORLD-001`/`002`, `SFX-WORLD-002`/`007` | Tap from far away walks Noah to the nearest valid spot, then opens; second tap cancels pending interaction |
| `CTRL-11` | Place a page in a Story Weave frame | Drag page to frame or tap page then frame | Drag/tap; keyboard focus + Enter; gamepad cursor + A | Frame 160×200 px; snap radius 56 px | `ANM-WORLD-005`, `SFX-WORLD-003` | Tapping a filled frame returns its page to the satchel; no page is consumed before Bind Story succeeds |
| `CTRL-12` | Bind Story (submit weave) | Tap Bind Story | Click or `Enter`; gamepad A | Enabled only when every frame is filled; debounce 400 ms | `ANM-WORLD-006`/`007`, `SFX-WORLD-004` | Double submit ignored; wrong order returns pages to satchel and shows clue |
| `CTRL-13` | Pause | Tap Pause | `Esc`; gamepad Start | Always available except during a <400 ms transition | `SCR-BIND-03` or `SCR-WORLD-04`, `SFX-UI-005` | Pause commits any completed action first and saves; never instantly exits |
| `CTRL-14` | Advance, skip or replay dialogue | Tap Advance; tap Skip | `Space`/`Enter` advance; click Skip; gamepad A advance, B skip | Advance debounce 150 ms; Skip visible for the full beat | `SFX-UI-012` page turn; `ANM-WORLD-013` | Skipping stores the beat as seen; `SCR-SYS-03` or pause menu replays seen beats |
| `CTRL-15` | Change settings | Tap controls | Mouse, keyboard, gamepad focus | Sliders step 10%; toggles debounce 200 ms; focus ring 4 px | `SFX-UI-003`/`004`, immediate preview for audio sliders | Settings save on change; rejecting nothing (no consent exists); text scale change reflows live |
| `CTRL-16` | Restore a shop room | Tap room → confirm | Click room, confirm; gamepad A | Confirm popup; button disabled if Lamplight is short | `ANM-HUB-001`, `SFX-UI-008`, `HAP-006` | Double confirm grants once; insufficient Lamplight shows needed amount without purchase prompt |
| `CTRL-17` | Select or replay a book | Tap book card/node | Click card; focus + Enter; gamepad A | Card target ≥220×300 px logical, 48 dp minimum | `ANM-MAP-001`/`002`, `SFX-UI-001` | Locked card opens a preview-only card; restored card opens Replay option, not a reset of best stars |

Input is mapped to intent (`SelectLeaf`, `DrawLeaf`, `MergeLeaves`, `BindPage`, `ShelveLeaf`, `Undo`, `ResetPress`, `Hint`, `MoveTo`, `Interact`, `PlacePage`, `SubmitWeave`, `Pause`, `AdvanceDialogue`, `ChangeSetting`, `RestoreRoom`, `SelectBook`) so touch, mouse, keyboard and gamepad share one action layer. Primary Bindery actions sit in the lower third on phones; no action requires two simultaneous touches.

## 3. Rules

### 3.1 Binding Press merge rule

- Each leaf has two properties: **Story Thread** (for example `TIDE`, `CREW`, `WIND`; shown by name, glyph and colour) and **tier** (1, 2 or 3; shown by 1-3 notches).
- Two tray leaves may merge only when both `thread` and `tier` are identical. The pair is removed and replaced by one leaf of the same thread at `tier + 1`.
- Maximum tier is 3. A tier-3 leaf cannot merge further (`MECH-001`).
- Merging is deterministic: no random result, no critical success, no paid or luck-based outcome.
- Only **productive merges** (a merge the current solver plan can use, or any legal merge that advances a required page route) count toward Press Streak feedback; every legal merge still changes state identically.

### 3.2 Draw, shelf and tray capacity

- Tray capacity is 12 leaves for every book (`ASM-006`, `DEC-005`).
- The **Quire Stack** is a face-up ordered queue. The top leaf is always visible and has a preview of the next two leaves (dimmed) so the player can plan.
- **Draw** moves the top leaf into the first free tray slot. Draw is disabled when the tray has 12 leaves or the stack is empty.
- **Shelve** moves one selected tray leaf to the **bottom** of the stack and frees its slot. Shelving never changes tier or thread.
- There is no discard and no leaf loss. Total leaf count is conserved: `tray + stack = remaining starting leaves + merged results`.

### 3.3 Undo and reset

- Undo is unlimited during a press and costs nothing. It reverses the most recent action exactly, including decrementing `folds_used` if that action was a merge.
- Undo does not reverse a completed book: binding the fourth page immediately locks the press state and opens the book transition.
- Reset Book returns tray, stack, card and fold count to the book's starting state. It requires the 1.2 s hold + confirmation (`ASM-009`) or the Press Jam confirmation path.
- Best stars already earned for a restored book are never reduced by replaying or resetting.

### 3.4 Contents Card and bind rule

- Every book has a **Contents Card** with exactly four slots, one per Story Page. A slot shows the required thread name, thread glyph, tier notches, page name and page-card art preview.
- A tray leaf binds only when its thread and tier exactly match an empty slot; the leaf is removed from the tray and the slot becomes filled.
- Wrong-thread or wrong-tier drops are rejected with a gentle wave and the slot's glyph/notches pulse; no penalty.
- When the fourth slot is filled, the press completes: input locks for the `ANM-BIND-012` Contents Complete and `ANM-BIND-013` Book Opens sequence, then the Book Opens transition saves and enables **Enter Book**.

### 3.5 Scoring and star rules

There is no numeric score. Mastery is expressed by 1-3 stars per book:

| Result | Condition | Award |
|---|---|---|
| 3★ Perfect Binding | `folds_used ≤ par_folds` | 3 stars, 3 Lamplight on first completion |
| 2★ Good Binding | `par_folds + 1 ≤ folds_used ≤ par_folds + 2` | 2 stars, 3 Lamplight on first completion |
| 1★ Bound | `folds_used > par_folds + 2` | 1 star, 3 Lamplight on first completion |

Boundary example using Book 1 (`par_folds = 6`): 5 folds → 3★; 6 folds → 3★; 7 folds → 2★; 8 folds → 2★; 9 folds → 1★. The same formula applies to all eight books (`par_folds` 6, 6, 6, 6, 8, 6, 8, 10). Stars never change the Lamplight grant and never gate a book, room or the finale (`DEC-006`). Only the player's best star result per book is stored.

### 3.6 Press Jam detection and recovery

A Press Jam is true only when **all** of these hold at a settled state:

1. `tray_count == 12`;
2. `stack_count == 0`;
3. no two tray leaves share thread and tier with tier < 3;
4. no tray leaf matches an empty Contents Card slot;
5. the Contents Card is incomplete.

On Jam, the press stops accepting merge/draw/shelve input and shows the Press Jam bar: **Rewind One Step** (primary, free, replaces Undo), **Reset Book** (secondary, confirmation), **Hint** (shows the state explanation and recommends the earliest undo). No currency, star, story flag or note is lost. Press Jam is a design safety net, not a failure screen (`DEC-004`).

### 3.7 Story Weave rule

- Each book has three Story Weave gates at world positions `x_fraction` 0.24, 0.52 and 0.82. Gate A accepts 1 page, Gate B accepts 1 page, Gate C accepts 2 pages in order.
- Opening a gate shows the gate clue, 1 or 2 empty frames and the unused pages available for that gate. Pages already consumed by earlier gates do not appear.
- The player may place, move and remove pages freely before submitting. **Bind Story** is enabled only when every frame is filled.
- On submit, the ordered page IDs are compared with the authored `solution`. Exact match: pages are consumed, the gate turns to `SOLVED`, `ANM-WORLD-008` restores the scene segment, and the next gate/Heart Page unlocks.
- Any mismatch: no page is consumed, `ANM-WORLD-007` gives a gentle non-punishing wobble, and the gate clue is shown again with the specific frame that is not yet right marked by a small ink dot. No fail count is stored.
- There is no timer and no partial credit. The answer is always derivable from the scene, page names, page art and clue (`MECH-004`).

### 3.8 Diorama exploration and collectibles

- Each world is a side-view stage with one walkable lane. Noah walks at 120 px/s along authored ground segments; there is no jump, fall, enemy or damage.
- Each world has three gate hotspots plus one optional Keepsake Note at an authored secondary spot. A hotspot shows a soft marker when Noah is within 160 px; tapping it from farther away walks Noah to the nearest valid approach point and opens it on arrival.
- A Keepsake Note can be collected once per save (`KEEP-01..KEEP-08`), grants +1 Lamplight, and is recorded in `SCR-SYS-03`. Re-entering a restored world shows it as collected with no second grant.
- Restored worlds can be replayed from the shelf. Replay keeps best stars and never removes Lamplight or notes.

### 3.9 Win, fail and session conditions

- **Book win:** the final gate is solved, the Heart Page sequence completes, and the Book Restored screen is reached. This saves best stars, first-clear Lamplight and the next unlock.
- **Game win:** Book 8 is restored and one of `ENDING-01..ENDING-03` is chosen at `STB-027`; `SCR-RESULT-02` plays the epilogue and the save records the chosen line and bookplate.
- **Fail:** none. Press Jam and wrong weaves are local recoverable states. There is no lose screen, life, energy, timer, streak or score penalty.
- **Simultaneous resolution:** if an action causes both a bind and a jam condition, the bind resolves first and the jam check runs after all animations settle. If the fourth page binds on the same frame as a merge, completion wins and the merge still resolves before the press locks.
- **Stopping:** every Book Restored screen and the shop hub are stopping points. Exiting during a press or world saves the settled state; the app never resumes mid-animation or mid-check.

### 3.10 State model

**Book lifecycle**

| State | Entry | Exit | Saved |
|---|---|---|---|
| `LOCKED` | New game or previous book not restored | Previous book restored → `AVAILABLE` | Yes |
| `AVAILABLE` | Unlocked, never opened | Enter press → `IN_PRESS` | Yes |
| `IN_PRESS` | Book selected at Hub | Fourth page bound → `PAGES_READY` | Yes, after every settled action |
| `PAGES_READY` | Contents Card full | Enter Book → `IN_WORLD` | Yes |
| `IN_WORLD` | World loaded | Final gate solved and Heart sequence done → `RESTORED` | Yes, gate mask per gate |
| `RESTORED` | Book Restored screen shown | Replay → `IN_PRESS` fresh; return → `RESTORED` | Best stars, first-clear flag, note flag |

**Binding Press sub-states**

| State | Event | Next | Rule |
|---|---|---|---|
| `PRESS_IDLE` | `START_BOOK` | `PRESS_IDLE` (loaded) | Load saved press or start state |
| `PRESS_IDLE` | `DRAW` | `RESOLVING` → `PRESS_IDLE` | Allowed if stack non-empty and tray < 12 |
| `PRESS_IDLE` | `MERGE_VALID` | `RESOLVING` → `PRESS_IDLE` | 260 ms tier 1→2, 360 ms tier 2→3; inputs queued |
| `PRESS_IDLE` | `MERGE_INVALID` | `PRESS_IDLE` | No state change; soft invalid feedback |
| `PRESS_IDLE` | `BIND_VALID` | `RESOLVING` → `PRESS_IDLE` or `CARD_COMPLETE` | Fourth bind goes to `CARD_COMPLETE` |
| `PRESS_IDLE` | `SHELVE` | `RESOLVING` → `PRESS_IDLE` | Selected tray leaf to stack bottom |
| `PRESS_IDLE` | `UNDO` | `PRESS_IDLE` | Pops last committed action, recomputes folds |
| `PRESS_IDLE` | `JAM_CHECK_TRUE` | `PRESS_JAM` | Free recovery only |
| `PRESS_JAM` | `UNDO` | `PRESS_IDLE` | Pops last action from jam state |
| `PRESS_JAM` | `RESET_CONFIRM` | `PRESS_IDLE` | Starting state |
| `CARD_COMPLETE` | animation end | `PAGES_READY` | Save, enable Enter Book |

**Story Weave sub-states**

| State | Event | Next | Rule |
|---|---|---|---|
| `WORLD_IDLE` | Enter hotspot range + `INTERACT` | `WEAVE_OPEN` | Camera frames the gate |
| `WEAVE_OPEN` | `PLACE_PAGE` / `REMOVE_PAGE` | `WEAVE_PLACED` / `WEAVE_OPEN` | No consumption before submit |
| `WEAVE_PLACED` | `SUBMIT_WEAVE` | `WEAVE_CHECK` | 400 ms debounce; all frames filled |
| `WEAVE_CHECK` | match | `WEAVE_SOLVED` | Consume pages, play restore |
| `WEAVE_CHECK` | mismatch | `WEAVE_OPEN` | Return pages, show clue and ink dot |
| `WEAVE_SOLVED` | animation end (third gate: + Heart Page) | `WORLD_IDLE` or `WORLD_RESTORED` | Unlock next gate; save mask |

### 3.11 Edge cases

- **Zero moves / no valid action:** covered by Press Jam; Hint recommends Undo.
- **Full tray and non-empty stack:** Draw disabled; player may merge, bind or shelve.
- **Empty stack and non-empty tray:** no Draw; merges/binds continue; jam only if no action exists.
- **Rapid taps:** navigation and submit debounced ≥300 ms (submit 400 ms); repeated Bind Page taps are idempotent because a bound leaf no longer exists in the tray.
- **Invalid input:** mismatched merge, wrong slot, wrong weave, tapping a locked card: all return to the same state with gentle visual/audio feedback and no loss.
- **Pause/resume and app background:** pause before opening an overlay; commit and save the last settled state; resume idle, never mid-tween.
- **Call/notification while walking or dragging:** cancel drag back to origin, pause world, restore audio focus, resume cleanly.
- **Drag released outside window:** cancel drag; no leaf is lost or duplicated.
- **Save failure (storage full/denied):** keep session in memory, show plain-language `SCR-SYS-05` with Retry and Continue Session; never blame the player; log no personal data.
- **Replaying a restored book:** press starts fresh; first-clear 3 Lamplight is not granted again; best stars only improve.
- **Re-entering a restored world:** solved gates remain solved; Keepsake stays collected; all dialogue replayable.
- **Corrupt content or save:** content is validated before build; corrupt save falls back to `.bak`, then offers a new game with an explanation.
- **Reduced motion / sound off:** all state changes remain visible via text, outline pulse and static cards; no action depends on audio or motion.

### 3.12 Restart and quit rules

- Rewind One Step from Press Jam restores playable state in under 1 second (`ASM-014`); Reset Book restores the starting recipe in under 1 second.
- Exiting the app mid-press saves the last settled action; there is no penalty and no confirmation needed for already-committed progress.
- Back from the Hub to Main Menu shows no confirmation because progress is saved on entry; Back from the Press opens Pause, never exits directly.
- Quit during a Book Restored screen is safe: the result is already committed.

## 4. Objects, collectibles and obstacles

This is not a physics game. All entries use deterministic grid/state rules; physics columns are `N/A — state rules`.

| Object ID | Name | Category | First book | Behaviour and states | Physics values | Counter-play / handling | Earning / use / limit | Psych rationale | Animation / sound IDs |
|---|---|---|---|---|---|---|---|---|---|
| `OBJ-001` | Loose Leaf — tier 1 | Merge object | Book 1 | Idle, picked, dragged, snapped, shelved; thread glyph + 1 notch | N/A — state rules | Drag to identical leaf or matching tier-1 slot; otherwise returns gently | Starting object, conserved by rules | Clear affordance and competence (Heuristic) | `ANM-BIND-003..006`, `SFX-BIND-001..004` |
| `OBJ-002` | Merged Leaf — tier 2/3 | Merge object | Book 1 | Result of two identical leaves; 2 or 3 notches; tier 3 cannot merge | N/A — state rules | Bind to matching slot or merge with identical tier 2 | Created only by legal merges | Mastery and goal gradient (Limited) | `ANM-BIND-007`, `008`, `SFX-BIND-005`, `006` |
| `OBJ-003` | Story Page | Bind object | Book 1 | In tray, bound to card, placed in weave frame, consumed on solve | N/A — state rules | Exact thread+tier to bind; exact authored order in weave | 4 per book, recreated on replay | Ownership of a made object (Heuristic) | `ANM-BIND-009`, `SFX-BIND-007` |
| `OBJ-004` | Contents Card | Goal display | Book 1 | 4 slots: empty, filled, hinted, mismatch wave | N/A — state rules | Shows required thread, tier, name, page art | One per book | Goal gradient and reduced uncertainty (Limited) | `ANM-BIND-012`, `SFX-BIND-012` |
| `OBJ-005` | Quire Stack | Supply queue | Book 1 | Ordered stack; top + next two preview; empty/non-empty | N/A — state rules | Draw top; shelve sends tray leaf to bottom | Conserves total leaves | Planning and predictability (Heuristic) | `ANM-BIND-001`, `002`, `011`, `SFX-BIND-003` |
| `OBJ-006` | Press Tray | Board | Book 1 | 12 slots; empty, occupied, valid target, 12/12 full | N/A — state rules | Slot highlight shows legal drop | Capacity 12 (`ASM-006`) | Light constraint without punishment (Heuristic) | `ANM-BIND-004..006`, `SFX-BIND-001..003` |
| `OBJ-007` | Silence Tear | World hotspot | Book 1 | Sealed-idle, active, solved; opens Story Weave | N/A — state rules | Walk within 160 px and interact | 3 per world | Curiosity and visible progress (Heuristic) | `ANM-WORLD-001`, `002`, `008`, `SFX-WORLD-002` |
| `OBJ-008` | Story Weave Frame | Puzzle slot | Book 1 | Empty, filled, wrong-marked, correct-locked | N/A — state rules | Place any unused page; remove before submit | 1 or 2 frames per gate | Clarity of narrative cause and effect (Limited) | `ANM-WORLD-005..007`, `SFX-WORLD-003`, `004` |
| `OBJ-009` | Keepsake Note | Collectible | Book 1 | Hidden-idle, shimmer, collected | N/A — state rules | Interact within range | One per world; +1 Lamplight once | Curiosity and completion (Heuristic) | `ANM-WORLD-014`, `SFX-WORLD-007` |
| `OBJ-010` | Lamplight | Currency | Book 1 | Integer 0-999; never decreases except room/trinket purchase | N/A — state rules | Spend only on five rooms and four trinkets | +3 per first book clear, +1 per Keepsake | Ownership and visible shop change (Heuristic) | `ANM-UI-016`, `SFX-UI-008` |
| `OBJ-011` | Blank Book | Story object | Hub from start | Locked silhouette, shimmer at 7/8, ready, open, written | N/A — state rules | Preview only until Books 1-7 restored | One; 0% visible from start | Mystery and long-term goal (Limited) | `ANM-HUB-003`, `SFX-WORLD-010` |
| `OBJ-012` | Restored Realm Overlay | World state | Each world | Hidden, partial after gates, full after Heart Page | N/A — state rules | No counter-play; pure visible consequence | One per world | Peak-end and ownership (Heuristic) | `ANM-WORLD-008`, `010`, `SFX-WORLD-006` |
| `OBJ-013` | Shop Room | Hub upgrade | Hub | Locked, affordable, restored | N/A — state rules | Confirm with Lamplight | Five rooms: costs 3, 3, 4, 5, 5; cosmetic only | Ownership and self-expression (Heuristic) | `ANM-HUB-001`, `SFX-UI-008`, `HAP-006` |
| `OBJ-014` | Noah | Player character | Book 1 | Idle, walk, interact, celebrate, gentle, surprised | N/A — kinematic lane | Player avatar; cannot fail or be harmed | One | Relatedness and agency (Heuristic) | `ANM-CHAR-001..004`, `SFX-CHAR-001..003` |
| `OBJ-015` | Scribble | Companion | Book 1 | Idle bob, point/hint, cheer, soft sigh | N/A — state rules | Never blocks input; hint gestures point to targets | One | Relatedness, warmth, gentle guidance (Heuristic) | `ANM-CHAR-005..007`, `SFX-CHAR-004..006` |
| `OBJ-016` | World NPC | Story character | Each world | Idle, greeting, thank-you; no fail state | N/A — state rules | Talk (optional), skip, replay | One per world | Relatedness and narrative closure (Heuristic) | `ANM-CHAR-008..025`, `SFX-WORLD-009` |
| `OBJ-017` | Hint Marker | Assist | Book 1 | Hidden, pulsing outline, arrow, text bubble | N/A — state rules | Always free; disappears after action | Unlimited | Autonomy and competence support (Limited) | `ANM-BIND-003`, `ANM-WORLD-014`, `SFX-UI-012` |

No power-ups, boosters, lives or paid consumables exist.

## 5. Physics and determinism

**N/A — not a physics game.** Merge, bind, shelve, undo, jam detection, star calculation, weave checking, progression and Lamplight are deterministic finite-state rules using integers and stable IDs. No Unity physics body, random number generator or frame-timing dependency affects outcome. Noah's walking is kinematic along authored 1D segments and never changes puzzle state.

- Canonical content replay is proven by `tools/verify_books.py` (min-fold plan, page bind order, capacity, weave order, star boundaries).
- The domain is replayed 100 times per book in EditMode tests to prove identical final state hashes; no device-specific tolerance is required.
- State changes are committed at action resolution (after 0 ms for draw/bind/undo, 260 ms for tier-2 merge, 360 ms for tier-3 merge). Pause and app background always wait for or fast-forward to the committed state.
- No low-FPS or high-speed physics edge exists; animations are presentation only and can be interrupted to their deterministic end state.

## 6. Tutorial and onboarding

The tutorial is 12 authored steps on Book 1. Each step teaches one idea, blocks only the wrong input softly and never adds a timer. Prompts are at most two short lines. The Skip button is visible in `SCR-BIND-03` / `SCR-WORLD-04` from step 2 onward; Skip sets `tutorial_complete` and replays the step's outcome as a simple toast. Replay Tutorial is in `SCR-SYS-01`.

| Step ID | Book / act | Trigger | Exact prompt (max 2 lines) | One idea taught | Safe practice | Exit condition |
|---|---|---|---|---|---|---|
| `TUT-001` | Press / start | Book 1 press opens | "This book is missing four pages. / Let's bind them together." | Goal and Contents Card | Read-only | Tap Continue |
| `TUT-002` | Press | Step 001 done | "Tap the Quire Stack to draw a loose leaf." | Draw | Any other input gives a soft nudge to the stack | One leaf drawn |
| `TUT-003` | Press | Stack drawn once | "Two leaves with the same thread can become one stronger page." | Thread match | Mismatched pairing not yet possible with one leaf | Second matching leaf drawn |
| `TUT-004` | Press | Two matching leaves in tray | "Drag one leaf onto its match to merge them." | Merge | Wrong pair returns gently and repeats prompt | Tier-2 leaf created |
| `TUT-005` | Press | First tier-2 leaf born | "This page matches your Contents Card. / Drag it into its slot." | Bind | Wrong slot pulses required glyph and notches | First slot filled |
| `TUT-006` | Press | First bind done | "Draw, merge and bind until all four pages are ready." | Combine the loop | Hints available; no fail | Four slots filled |
| `TUT-007` | Book open | Fourth slot filled | "The book is whole. / Tap Enter Book to step inside." | Pages open a world | Only Enter Book and Pause active | World loaded |
| `TUT-008` | World / act 1 | World loaded | "Tap the path to walk with Noah." | Point-to-walk | Tapping elsewhere clamps to lane | Noah reaches 40% width |
| `TUT-009` | World / act 1 | Near first tear | "A Silence tear! Walk closer and tap it." | Interact and range | Prompt appears at ≤160 px | Weave opens |
| `TUT-010` | Weave A | Weave opens | "Place the page that answers the scene. / Then tap Bind Story." | Weave order and clue | Wrong page returns with clue | Gate A solved |
| `TUT-011` | World / act 2 | Gate A solved | "Each tear has its own clue. / Tap Hint any time you want a nudge." | Hints are free | Any input works; Hint highlights next action | Gate B solved |
| `TUT-012` | World / act 3 | Gate C solved / Heart Page | "You did it! The story remembers its colour." | Payoff and closure | Read-only; Continue to result | Book Restored reached |

**First-eight-book onboarding roadmap**

| Book | New idea introduced | Practice | Mastery check |
|---|---|---|---|
| Book 1 | All six core controls | 4 pages, 3 gates, free hints | Player can explain why the page matches the slot |
| Book 2 | Decoy thread leaves (`CLOUD`) | 12 fragments, 2 decoys | Player recognizes a thread with no Contents Card slot |
| Book 3 | A tier-3 page and a 3-leaf decoy thread | 13 fragments, 1 tier-3 page | Player plans two tier-2 merges into one tier-3 |
| Book 4 | Relief pacing and a two-page final weave | 12 fragments, 2 decoys | Player reads the "first… then…" clue order |
| Book 5 | Two tier-3 pages in one recipe | 15 fragments, 3 decoys | Player spends folds only on needed pages |
| Book 6 | Relief after a hard book; nested thread page | 12 fragments, 2 decoys | Player uses shelving to reach a deeper leaf |
| Book 7 | 16 fragments and 3-4 decoy leaves | 16 fragments, 1 tier-3 first page | Player keeps tray below capacity through planning |
| Book 8 | Finale: two tier-3 pages before the two-page weave | 18 fragments, 4 decoys | Player completes within par 10 or accepts 1-2★ and still finishes |

Accessibility variants for every prompt: larger text reflows the bubble; captions carry all tutorial cues; reduced motion replaces pointing bounce with a static outline; sound off uses the same text plus an ink-arrow glyph; keyboard/gamepad focus lands on the prompted control. Tutorial is ad-free and has no purchase prompt because neither exists.

## 7. Hints, undo and assist

- **Hint button:** always visible in the Bindery top bar and in a Story Weave frame. Unlimited and free (`REQ-015`). No rewarded ads or paid hints exist.
- **Press hint:** `HintSolver` searches the live state with actions Draw, Merge, Bind and Shelve, minimizing folds to completion. It highlights the next legal action's targets and shows a one-line prompt: "Draw the top leaf", "Merge these two", "Bind this page" or "Shelve this leaf." If no solution exists from the player's state, it highlights Undo and says "Undo one step to reopen the path." The solver is bounded to 200,000 states; authored recipes are proven well below this in validation.
- **Weave hint:** highlights the next frame and the correct page for it based on the authored `solution` and the pages currently placed.
- **Undo:** unlimited and free during a press; decrements folds if it reverses a merge; does not reduce earned stars on an already-restored book.
- **Auto-assist:** after three consecutive incorrect weave submissions or one Press Jam, the Hint button pulses once and Scribble's hint marker activates. It never interrupts, never blocks input and never mentions payment. The choice to use it is stored only as a local tutorial flag.
- **Exploration hint:** if the player has not moved for 20 seconds in a world, Scribble points toward the next unresolved tear once; input resumes immediately.

## 8. Failure and recovery

- There is no lose screen. Press Jam uses the recovery bar in §3.6; wrong Story Weave uses the clue state in §3.7.
- Rewind and Reset return to playable state in under 1 second on target hardware (`ASM-014`).
- Near-miss messages are truthful and skill-based only: for example "One page left" appears only when exactly one Contents Card slot remains; "Not yet — try the other page first" appears only on a real weave mismatch. No chance-based or paid outcome shows a near-miss.
- Recovery never costs Lamplight, stars, lives, time or story progress. There is no interstitial and no purchase prompt.

## 9. Mechanic list and rationale

| Mechanic ID | Name | Description and rules | Introduced | Mastery arc | Psych rationale (need, principle, evidence strength) | UX risk and mitigation |
|---|---|---|---|---|---|---|
| `MECH-001` | Leaf Merge | Merge two identical thread+tier leaves into the next tier; max tier 3 | Book 1, press | Learn: merge a pair → Practice: route 3-4 threads → Expert: hit par by avoiding decoy merges | Competence, clear cause and effect (Limited / Heuristic) | Chore risk: keep press 60-120 s, show page art on every slot, immediate world payoff |
| `MECH-002` | Bind Pages | Bind exact thread+tier leaves into four Contents Card slots; completing opens the book | Book 1, press | Learn: bind one page → Practice: all four → Expert: plan order to preserve tray space | Ownership, goal gradient (Heuristic) | Ambiguity risk: slot always shows glyph, notches, name and page art; no colour-only matching |
| `MECH-003` | Diorama Walk | Walk Noah along a 2.5D stage lane; approach and interact with tears and Keepsake Notes | Book 1, world | Learn: tap to walk → Practice: spot markers → Expert: find the optional Keepsake without a marker | Autonomy, curiosity, relatedness (Heuristic) | Lostness risk: single lane, soft marker at 160 px, Scribble points after 20 s idle |
| `MECH-004` | Story Weave | Place unused pages in 1-2 frames in the authored order; exact match restores the world, mismatch shows a clue | Book 1, world | Learn: single frame with direct clue → Practice: two-page "first… then…" order → Expert: clues infer order from scene and dialogue | Competence, "aha" insight (Limited) | Triviality risk: clues require reading scene state; gate C orders two pages; later clues are less direct |
| `MECH-005` | Shop Restoration | Spend Lamplight on five cosmetic rooms and four shelf trinkets in any affordable order | Hub after Book 1 | Learn: buy first room → Practice: choose order → Expert: complete all rooms and trinkets with Keepsakes | Ownership, self-expression (Heuristic) | Grind risk: fixed grants cover all functional rooms; no repetition required |
| `MECH-006` | Final Line | Choose one of three prewritten lines for the last page of *The Book of Noah* | Book 8 finale | Only at finale; player sees all three lines and can change before confirming | Autonomy, self-expression, closure (Research / Limited) | Over-promise risk: choice changes only the epilogue sentence and bookplate, stated honestly before confirm |

## 10. Prototype acceptance criteria

- [x] Core mechanic (merge, bind, weave) is explained simply and playable in a one-book prototype.
- [x] Player goal, rules, feedback and consequence are specified with exact state transitions.
- [x] Win / retry / pause / exit paths are specified; fail is replaced by reversible Press Jam and weave retry.
- [x] The one thing that must be fun (merged page visibly heals the world) is tested first.
- [x] Every mechanic has a Psych Rationale and edge cases recorded.
- [x] No unsupported feature is included only because it is common in the genre; no ads, shop currency packs, lives, daily gifts or boosters.
- [ ] Gate 4 prototype pass test has real evidence — **HOLD — awaiting prototype test results** (see `test-notes.md`).

## 11. Compliance note

This file implements the required outputs of `modules/mechanics-and-interaction.md`: core loop and layers, control map, exact rules, scoring boundaries, objects, determinism statement, 12-step tutorial, hints/undo/assist, recovery, mechanic rationale and prototype criteria. It does not duplicate level curve, reward timings, UI layouts or accessibility thresholds; those live in `levels.md`, `reward-map.md`, `screens-and-ui.md` and `accessibility-localization.md`. The only unresolved acceptance item is empirical Gate 4 evidence, correctly marked `HOLD`.
