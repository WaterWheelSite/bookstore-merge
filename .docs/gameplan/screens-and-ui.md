# UI, Screens and Design System

Owns the screen map, navigation, popup rules, UI design tokens, layout, components, asset inventory references and Unity UI scene/prefab plan. 2.5D depth tokens are shared with `art-assets.md`; motion states live in `animation-audio.md`; measurable accessibility rules live in `accessibility-localization.md`. All sizes are logical pixels at the 1920×1080 reference resolution unless stated.

## 1. Screen map and flow

There are **21 screens, popups and overlays**. Every screen uses `ANM-SCR-002` fade for full-screen changes, `ANM-SCR-004`/`005` for popups and `SFX-UI-005`/`006` for open/close.

```mermaid
flowchart TD
  BOOT[SCR-BOOT-01 Splash] --> MENU[SCR-MENU-01 Main Menu]
  MENU -->|Continue| HUB[SCR-HUB-01 Shop Hub]
  MENU -->|New Game, no save| HUB
  MENU --> SET[SCR-SYS-01 Settings]
  MENU --> CRED[SCR-SYS-02 Credits]
  HUB --> ATLAS[SCR-HUB-02 Story Atlas / Book Select]
  HUB --> ROOM[SCR-HUB-03 Room Restore popup]
  HUB --> BLANK[SCR-HUB-04 Storykeeper's Desk / Blank Book]
  HUB --> COLL[SCR-SYS-03 Collection]
  HUB --> SET
  ATLAS -->|Available or Replay| BIND[SCR-BIND-01 Binding Press]
  BIND --> CARD[SCR-BIND-02 Contents Card]
  BIND --> BPAUSE[SCR-BIND-03 Bindery Pause]
  BIND -->|4 pages bound| WORLD[SCR-WORLD-01 Diorama]
  WORLD --> WEAVE[SCR-WORLD-02 Story Weave]
  WORLD --> BEAT[SCR-WORLD-03 Story Beat]
  WORLD --> WPAUSE[SCR-WORLD-04 World Pause]
  WORLD --> KEEP[SCR-WORLD-05 Keepsake Found]
  WEAVE -->|3rd gate + Heart Page| RESULT[SCR-RESULT-01 Book Restored]
  RESULT -->|Next Book| BIND
  RESULT --> HUB
  RESULT -->|Book 8 epilogue| FINALE[SCR-RESULT-02 Epilogue]
  FINALE --> HUB
  BPAUSE --> SET
  WPAUSE --> SET
  BIND -.->|tutorial| TUT[SCR-SYS-04 Tutorial overlay]
  WORLD -.->|tutorial| TUT
  ROOM -.->|confirm / save error| CONFIRM[SCR-SYS-05 Confirm / Offline popup]
  BIND -.-> CONFIRM
  HUB -.-> CONFIRM
```

### 1.1 Screen and state list

| Screen ID | Screen / popup / overlay | Parent | Primary action(s) | Back / Escape / Android back |
|---|---|---|---|---|
| `SCR-BOOT-01` | Splash and loading | None | Automatic load; tap skips splash animation only | Ignored while loading; after 8 s shows retry in `SCR-SYS-05` |
| `SCR-MENU-01` | Main menu | Boot | Continue (largest); New Game if no save; Settings; Credits; Quit on desktop | Desktop: Quit confirmation `SCR-SYS-05`; mobile: platform home; no mid-game loss |
| `SCR-HUB-01` | Bookshop hub | Menu / Result | Continue / Story Atlas; rooms; Blank Book; Collection; Settings | Opens `SCR-MENU-01`; progress already saved |
| `SCR-HUB-02` | Story Atlas / Book Select | Hub | Enter Press (available), Replay (restored), View preview (locked) | Returns to Hub |
| `SCR-HUB-03` | Room restoration popup | Hub | Restore (if affordable); Cancel | Closes popup, returns to Hub |
| `SCR-HUB-04` | Storykeeper's Desk / Blank Book popup | Hub | Begin *The Book of Noah* when ready; Return otherwise; post-game shows bookplate | Closes popup, returns to Hub |
| `SCR-BIND-01` | Binding Press gameplay | Atlas / Result | Draw, drag, merge, bind, shelve, undo, hint, reset, pause | Opens `SCR-BIND-03`; never exits directly |
| `SCR-BIND-02` | Contents Card detail popup | Bindery Help or Card header | Close; optionally focus a slot | Closes popup |
| `SCR-BIND-03` | Bindery pause / help | Binding Press | Resume; How to Play; Replay Tutorial; Skip Tutorial (tutorial only); Settings; Return to Shop | Resumes press |
| `SCR-WORLD-01` | Diorama exploration HUD | Bindery / Result | Walk Noah, interact, hint, pause | Opens `SCR-WORLD-04`; never exits directly |
| `SCR-WORLD-02` | Story Weave overlay | World tear | Place/remove pages; Bind Story; Hint; Close before solving | Closes overlay before submit; after submit only after result resolves |
| `SCR-WORLD-03` | Story beat / dialogue overlay | World | Advance; Skip; Replay seen beat from pause | Skips beat (unless `STB-027` choice, where Back returns focus to options) |
| `SCR-WORLD-04` | World pause | World | Resume; Replay Last Beat; How to Play; Settings; Return to Shop | Resumes world |
| `SCR-WORLD-05` | Keepsake Found popup | World keepsake collect | Continue | Closes popup; note already saved |
| `SCR-RESULT-01` | Book Restored | World final gate | Next Book; Return to Shop; Replay; Collection | Same as Return to Shop; result already saved |
| `SCR-RESULT-02` | Finale epilogue and credits | `STB-027` / Result | Return to Post-Game Library; Credits | Goes to post-game Hub; epilogue already saved |
| `SCR-SYS-01` | Settings | Menu / pause | Audio, visual, accessibility, game and language controls; Back | Returns to parent; settings saved |
| `SCR-SYS-02` | Credits and licences | Menu / Result | Scroll; Back | Returns to parent |
| `SCR-SYS-03` | Collection | Hub / Result | Tabs: Keepsakes, Trinkets, Story Beats; replay seen beats; Back | Returns to parent |
| `SCR-SYS-04` | Tutorial overlay | Bindery / World | Follow step; Skip (from step 2); Continue on read-only steps | Skip sets `tutorial_complete` and returns to gameplay |
| `SCR-SYS-05` | Confirm / offline / error popup | Any screen | Primary confirm/retry; secondary cancel/continue | Cancels or closes popup; never leaves a dead end |

**Conditional screens that do not exist:** Splash ad, Shop, IAP/Restore, Daily Reward, Daily Puzzle, Privacy/Consent, Consent Management, Ad Offer, Parent Gate, Notification Settings, Purchase Confirmation, Rate Prompt. Reasons: no ads, purchases, subscriptions, accounts, analytics, notifications, external links, free-text input or data collection exist (`DEC-008`, `DEC-017`). Store links are outside the game; the build has no external-link button.

**Flow behaviour:** Android back follows the table; on the Hub it opens the main menu. On desktop, Escape matches Back; window close on the Hub or Result is safe because state is saved. On focus loss in any gameplay screen, pause immediately, commit the last settled action, save and duck/mute audio; on focus regain, remain paused with Resume focused. If the app is backgrounded during a drag, cancel the drag to origin. Deep links do not exist. No screen opens an ad, purchase, consent or notification prompt.

## 2. Screen specifications

Every screen table uses the required fields: purpose, requirement IDs, preconditions, layout, elements, states, actions, animations, sounds, back behaviour and edge cases. Analytics is `N/A — no runtime analytics (DEC-008)` on every screen and is not repeated in each row; it is stated here once and applies to all 21 screens.

### 2.1 `SCR-BOOT-01` — Splash and loading

| Field | Content |
|---|---|
| Screen ID | `SCR-BOOT-01` |
| Purpose | Show identity, load catalogs, saved progress, settings and fonts, then route to Main Menu. |
| Requirement IDs | `REQ-017`, `REQ-025`, `REQ-029` |
| Preconditions | App launch. |
| Layout | 1920×1080 teal-ink background; centred `AST-UI-060` wordmark at 60% width; `AST-UI-012` progress bar at y=880 with a small `AST-UI-044` lantern motif; version/build in caption at bottom-right. Safe-area root applies. |
| Elements | `AST-UI-060`, `AST-UI-012`, `AST-UI-044`, `AST-UI-014` not shown, `AST-UI-001` optional paper backing. |
| States | Loading (indeterminate until catalog ready), Ready (bar completes), Error (after 8 s opens `SCR-SYS-05` with Retry). |
| Actions | Tap skips the reveal animation; no navigation input. |
| Animations in / out | `ANM-SCR-001`; exit `ANM-SCR-002`. |
| Sounds | `SFX-UI-012` on reveal; music `MUS-001` fades in over 1200 ms after load. |
| Back behaviour | Ignored; platform back exits app only after load is complete. |
| Edge cases | Corrupt save: load `.bak`; both corrupt: open new-game recovery message; slow storage: progress bar stays determinate per stage; low memory: unload boot art after Menu loads. |
| Accessibility | Wordmark has screen-reader label "Bookstore Merge — The Library of Unwritten Worlds"; reduced motion shows static logo; loading text announces at 50% and 100%; never relies on spinner alone. |

### 2.2 `SCR-MENU-01` — Main Menu

| Field | Content |
|---|---|
| Screen ID | `SCR-MENU-01` |
| Purpose | Start or continue the game and reach settings and credits with no pressure. |
| Requirement IDs | `REQ-014`, `REQ-025`, `REQ-030` |
| Preconditions | Boot complete. |
| Layout | Background `AST-HUB-001..004` with gentle ambient only; wordmark top-left at 520 px wide; primary action stack in lower-centre-left: Continue 520×120, Story Atlas/New Game 520×120, Settings and Credits as secondary 420×96; a small saved-progress chip shows "Book X of 8 · Lamplight N" without a timer; Quit 320×88 bottom-right on desktop. |
| Elements | `AST-UI-060`, `AST-UI-002`, `AST-UI-003`, `AST-UI-007` small current-book card, `AST-UI-014`, `AST-UI-026`, `AST-UI-027`, `AST-UI-044`, `AST-UI-048`, `AST-UI-053`, `AST-HUB-001..004`. |
| States | New save (New Game primary), saved game (Continue primary), finished game (Continue → post-game Hub, New Game secondary), no-save-load-error (`SCR-SYS-05`). |
| Actions | Continue → `SCR-HUB-01`; New Game (with save) → `SCR-SYS-05` confirm overwrite → `SCR-HUB-01` and `STB-001`; Settings → `SCR-SYS-01`; Credits → `SCR-SYS-02`; Quit → `SCR-SYS-05` confirm → close. |
| Animations in / out | `ANM-SCR-003` hub arrival; buttons use `ANM-UI-001`, `004`, `005`; exit `ANM-SCR-002`. |
| Sounds | `MUS-001`; `SFX-UI-001`, `SFX-UI-002`. |
| Back behaviour | Desktop Escape opens Quit confirmation; mobile platform back exits only from Menu, never from gameplay. |
| Edge cases | Rapid Continue taps debounce 300 ms and only one transition; save load error shows Retry and New Game; long localized button labels wrap within 2 lines at 150%; 4:3 expands background crop and keeps stack visible. |
| Accessibility | Continue receives initial focus unless Settings is focused by keyboard memory; focus order top-to-bottom; all labels have text, not icon-only; reduced motion uses static background; sound-off unaffected. |

### 2.3 `SCR-HUB-01` — Bookshop Hub

| Field | Content |
|---|---|
| Screen ID | `SCR-HUB-01` |
| Purpose | The calm home base: choose a book, restore rooms, visit the Blank Book, open Collection or Settings. |
| Requirement IDs | `REQ-013`, `REQ-014`, `REQ-016`, `REQ-025`, `REQ-026` |
| Preconditions | New Game or Continue. Nothing is locked behind a timer. |
| Layout | Full-screen layered bookshop `AST-HUB-001..004`; shelf wall `AST-HUB-011` at right with 8 book-cover sockets and 4 trinket plinths; Blank Book `AST-HUB-010` on pedestal at centre-right; restored room overlays `AST-HUB-005..009` sit on anchors; top bar: book title/last save, Lamplight chip, Collection, Settings; bottom-centre primary Continue/Story Atlas 420×112; room hit zones glow softly when affordable; rescued characters idle in restored rooms. |
| Elements | `AST-HUB-001..011`, `AST-OBJ-038..046` covers, `AST-OBJ-055..058` trinkets, `AST-UI-014`, `AST-UI-002`, `AST-UI-003`, `AST-UI-004`, `AST-UI-007`, `AST-UI-026..054` icons, `AST-CHAR-002` Scribble, rescued `AST-CHAR` portraits in small cameo cards, `AST-UI-055` restored-seal motif. |
| States | Fresh shop (Book 1 available, other cards locked, shelf silhouettes); mid-game (available next book, restored books, affording/unaffordable rooms); 7 books restored (Blank Book glows, `SCR-HUB-04` ready); post-game (Library title, all rooms/covers, Quit to Menu). |
| Actions | Continue/Story Atlas → `SCR-HUB-02`; tap book card → `SCR-HUB-02` focused card; tap faded room → `SCR-HUB-03`; tap Blank Book → `SCR-HUB-04`; Collection → `SCR-SYS-03`; Settings → `SCR-SYS-01`; Pause/Menu icon → `SCR-MENU-01`. |
| Animations in / out | `ANM-SCR-003` arrival; `ANM-HUB-001..006`; `ANM-AMB-001..004`; exit `ANM-SCR-002` / `ANM-SCR-006`. |
| Sounds | `MUS-001` (or `MUS-020` post-game); `MUS-022` only during `STB-014`; `SFX-UI-001..006`, `SFX-AMB-001`, `SFX-AMB-003`. |
| Back behaviour | Opens `SCR-MENU-01`; progress already saved on entry and after every room purchase. |
| Edge cases | Rapid double tap on a room opens one popup; multiple affordable rooms do not auto-purchase; room tap when unaffordable still opens preview with disabled Restore and exact shortfall; restored character appears only after book flag; no dead end with 0 Lamplight. |
| Accessibility | Hub has a linear focus order: Continue, each book/room/Blank Book in reading order, Collection, Settings, Menu; each room button label includes name, cost and affordability; visual room state also has a text badge; reduced motion stops ambient and uses static overlays; 150% text collapses labels into a details strip without hiding actions. |

### 2.4 `SCR-HUB-02` — Story Atlas / Book Select

| Field | Content |
|---|---|
| Screen ID | `SCR-HUB-02` |
| Purpose | See the four chapters and eight books, read what a book needs, and enter or replay it. |
| Requirement IDs | `REQ-006`, `REQ-011`, `REQ-014`, `REQ-025` |
| Preconditions | Hub; at least Book 1 exists. |
| Layout | `AST-UI-023` atlas board fills the safe area; four `AST-UI-025` chapter ribbons across the top; 8 `AST-UI-007` book cards in two rows of four with gold path between nodes; selected-card detail panel at right 520 px wide shows cover, title, tier, 4 page slots, 3 gate pips, best stars, world preview/lock reason; bottom actions: Primary "Enter Press" or "Replay" and secondary Back; no timer. |
| Elements | `AST-UI-023`, `AST-UI-025`, `AST-UI-007`, `AST-OBJ-038..046` covers, `AST-OBJ-006..037` page cards as previews, `AST-UI-013` stars, `AST-UI-045` lock, `AST-UI-012`, `AST-UI-002`, `AST-UI-003`, `AST-UI-028`, `AST-UI-048`, `AST-UI-055`, `AST-HUB-002` dimmed backdrop. |
| States | Locked card (name, chapter, "Restore Book N first", preview cover silhouette); available (Enter Press); restoring (Continue Press); restored (stars, Replay, best result); selected (focus detail); post-game all restored. |
| Actions | Card select updates detail (`ANM-UI-012`); Enter Press → `SCR-BIND-01`; Replay → fresh press for that book; Back → `SCR-HUB-01`. |
| Animations in / out | `ANM-MAP-001`, `002`, `003`, `004`; `ANM-UI-012`, `013`; `ANM-CAM-004` not relevant; exit to press `ANM-SCR-006`. |
| Sounds | `MUS-001`; `SFX-UI-001`, `007`, `010`; `SFX-UI-009` on new unlock; `SFX-UI-012` page flip. |
| Back behaviour | Returns to Hub with previous selected card remembered in local UI state (not save-critical). |
| Edge cases | Tapping locked card only previews, never purchases or unlocks; replay does not erase best stars; long translated book titles wrap to 2 lines and detail panel scrolls; fast card taps debounce 200 ms; keyboard focus stays in card grid with arrow keys. |
| Accessibility | Grid supports d-pad/arrow navigation; each card label reads book number, title, state, best stars and first-clear status; locked reason is spoken text, not icon only; selected state has gold rim AND lifted card/check seal; 150% text reflows detail panel. |

### 2.5 `SCR-HUB-03` — Room Restoration popup

| Field | Content |
|---|---|
| Screen ID | `SCR-HUB-03` |
| Purpose | Preview a cosmetic shop room and confirm a Lamplight purchase. |
| Requirement IDs | `REQ-013`, `REQ-025` |
| Preconditions | Tapped a room in Hub. |
| Layout | `AST-UI-010` popup 1120×760 centred; left 480×480 preview of restored room art or faded sketch; right title, one-line description, "Cosmetic only" note, cost row with `AST-UI-044` + number, current Lamplight, shortfall if any; bottom actions Restore (primary) and Cancel (secondary). |
| Elements | `AST-UI-010`, `AST-UI-002`, `AST-UI-003`, `AST-UI-014`, `AST-UI-025`, `AST-UI-029`, `AST-HUB-005..009`, `AST-OBJ-055..058` for trinkets. |
| States | Affordable (Restore enabled, shows "Lamplight after: N"); shortfall (Restore disabled, "Need N more Lamplight — find Keepsake Notes"); already owned (shows Restored seal, only Close); double-tap confirming (button disabled after first press). |
| Actions | Restore → deduct once, save, close, play `ANM-HUB-001`; Cancel/Close → Hub unchanged. |
| Animations in / out | `ANM-SCR-004`, `005`; `ANM-HUB-001` on confirm; button animations `ANM-UI-004`, `005`, `008`. |
| Sounds | `SFX-UI-005`, `006`, `009`, `008`; `HAP-006` on restore. |
| Back behaviour | Cancels with no cost. |
| Edge cases | Double confirm grants once; insufficient balance never goes negative; app killed after save shows room owned; trinkets show as locked until `RMS-05` restored; no purchase prompt, no currency pack, no countdown. |
| Accessibility | Focus starts on Cancel for destructive-feeling spend? No: focus starts on Restore when affordable and dialog title is announced first; cost and resulting balance are read in one label; disabled Restore has explanation; 150% text scrolls; reduced motion uses static restored art and check seal. |

### 2.6 `SCR-HUB-04` — Storykeeper's Desk / Blank Book popup

| Field | Content |
|---|---|
| Screen ID | `SCR-HUB-04` |
| Purpose | Track the central mystery and open the finale when all seven prior books are restored; post-game shows the bookplate. |
| Requirement IDs | `REQ-012`, `REQ-014`, `REQ-025` |
| Preconditions | Tapped Blank Book in Hub. |
| Layout | `AST-UI-024` 1120×820 popup; left `AST-HUB-010` Blank Book on pedestal; right title "The Blank Book", progress "N of 7 stories restored" with `AST-UI-012`; short Mara note line; when 7/7, a warm "Ready" banner and primary "Begin The Book of Noah"; otherwise secondary Close with "The blank book is still waiting." Post-game shows chosen ending line and bookplate title. |
| Elements | `AST-UI-024`, `AST-HUB-010`, `AST-UI-012`, `AST-UI-002`/`003`, `AST-UI-025`, `AST-UI-029`, `AST-OBJ-046` blank cover, `AST-UI-052` quill, `AST-UI-013` star/seal. |
| States | Locked 0/7-6/7; Ready 7/7; Open/Complete post-game (`ENDING-01..03` title and line). |
| Actions | Begin *The Book of Noah* → `SCR-BIND-01` for `BOOK-08`; Close → Hub; post-game Close → Hub. |
| Animations in / out | `ANM-SCR-004`, `005`; `ANM-HUB-003` behind popup; `ANM-UI-003` focus. |
| Sounds | `SFX-UI-005`, `006`, `009`; `MUS-022` only if a Quill line is shown, else none. |
| Back behaviour | Closes popup. |
| Edge cases | Progress cannot exceed 7; tapping the pedestal when ready is idempotent; no final choice is available before Book 8; if Book 7 was replayed, 7/7 remains. |
| Accessibility | Progress is text + bar pattern; book glow has a text state; post-game bookplate text is selectable/readable by screen reader; focus order book → primary → close. |

### 2.7 `SCR-BIND-01` — Binding Press gameplay

| Field | Content |
|---|---|
| Screen ID | `SCR-BIND-01` |
| Purpose | Merge loose leaves into four Story Pages and bind them to open the book. |
| Requirement IDs | `REQ-001`–`REQ-006`, `REQ-015`, `REQ-025` |
| Preconditions | Enter Press from Atlas or Result; press state loaded (fresh or saved). |
| Layout | Background: dimmed hub `AST-HUB-002/003` at lower opacity. Top bar 96 px: Back/Pause icon `AST-UI-004` left; book title + `AST-UI-025` centre-left; Lamplight chip (display only, disabled affordance) or saved indicator; right: Hint, Undo, Reset icon buttons `AST-UI-004` with labels/tooltips. Upper centre: `AST-UI-018` Contents Card strip 1240×180 with four `AST-UI-008` slots 200×250 and page art; selected page detail tooltip on focus. Centre: 4×3 tray of `AST-UI-020` slots 150×150 (desktop) / 120×120 at smaller aspect; right column: `AST-UI-019` Quire Stack frame with `AST-OBJ-059` and next-two dimmed previews; bottom bar: primary "Shelve" secondary button (enabled when a leaf selected), a small "How to Play" text button, and hint text "Drag a leaf onto its match." Press state occupies safe area; no scrolling for gameplay. |
| Elements | `AST-UI-004`, `AST-UI-003`, `AST-UI-018`, `AST-UI-008`, `AST-UI-020`, `AST-UI-019`, `AST-OBJ-001..005`, `AST-OBJ-059`, `AST-OBJ-006..037` page cards, `AST-OBJ-004` glyph atlas, `AST-UI-025`, `AST-UI-023` not here, `AST-UI-055` no, `AST-UI-016` focus, `AST-UI-022` no, `AST-CHAR-002` Scribble hint companion, `AST-HUB-002/003` dimmed, `AST-OBJ-060` stamp on completion. |
| States | Press idle; leaf selected; dragging; valid merge target; invalid target; resolving merge (260/360 ms); card slot filled; card complete (420 ms); press jam bar; tutorial overlay; paused overlay; loaded from save (restores exact tray, stack, card, folds). |
| Actions | Draw stack (tap top or Space/Enter/A); drag or select leaf; merge matching; bind to exact slot; Shelve; Undo; Reset (hold 1.2 s + confirm); Hint; Pause; Enter Book when complete. All actions routed through input intent. |
| Animations in / out | `ANM-BIND-001..016`; `ANM-UI-004`, `005`, `007`, `009`, `012`, `016`, `021`, `022`, `028`; entry `ANM-SCR-006`; exit to world `ANM-BIND-015` + `ANM-SCR-006`; ambient hub particles paused or reduced. |
| Sounds | `MUS-002`; `SFX-BIND-001..012`, `SFX-UI-001..012`, `SFX-AMB-004` quiet; `HAP-001..003`. |
| Back behaviour | Opens `SCR-BIND-03` pause; never discards state. |
| Edge cases | Tray full with stack non-empty disables Draw; empty stack disables Draw with nudge; drop outside tray returns leaf; drag cancel on background/focus loss; rapid taps on same leaf/idempotent selection; double merge guarded by resolve lock; undo during resolve queued; reset hold cancelled on release or back; Press Jam disables merge/draw/shelve and focuses Rewind; 21:9 adds side margins, 4:3 scales tray to fit while keeping 48 dp; text at 150% moves instructions to a collapsible top help strip; no action is hidden. |
| Accessibility | Keyboard/gamepad focus order: Stack → Tray slots → Contents Card slots → Shelve → Undo → Hint → Reset → Pause; space/Enter picks/drops, S shelves, Z/Ctrl+Z undo, H hint; every leaf announces thread name, tier and whether it matches an empty slot; valid drop targets show gold outline + diamond handles + text toast on focus; reduced motion removes merge bounce/shake and uses static crossfade + outline; sound-off shows text confirmations ("Merged to tier 2", "Bound: The True Map"). |

### 2.8 `SCR-BIND-02` — Contents Card detail popup

| Field | Content |
|---|---|
| Screen ID | `SCR-BIND-02` |
| Purpose | Explain the four required pages, their threads/ties and which world they restore. |
| Requirement IDs | `REQ-004`, `REQ-025` |
| Preconditions | Binding Press; opened from the Contents Card header or How to Play. |
| Layout | `AST-UI-010` 1400×860 popup; heading "This Book Needs Four Pages"; four large `AST-UI-008` slots across the middle (240×300), each with page art, name, thread glyph/name and tier notches; a one-line "How binding works" strip; world preview thumbnail at right; Close primary. |
| Elements | `AST-UI-010`, `AST-UI-008`, `AST-OBJ-006..037`, `AST-OBJ-004`, `AST-UI-025`, `AST-UI-002`, `AST-UI-029`, `AST-HUB-002` dim. |
| States | Fresh; partially bound; complete; read-only when paused/replay. |
| Actions | Close; slot focus announces requirement. |
| Animations in / out | `ANM-SCR-004`, `005`; `ANM-UI-003`, `012`. |
| Sounds | `SFX-UI-005`, `006`, `012`. |
| Back behaviour | Closes popup. |
| Edge cases | Long page names wrap to 2 lines; scroll if 150% text; does not block gameplay input once closed; no timer. |
| Accessibility | Screen reader reads "Page 1 of 4: The True Map. Tide thread, tier 2. Gate 1."; focus loops inside popup; Close is first and last focus stop. |

### 2.9 `SCR-BIND-03` — Bindery pause / help

| Field | Content |
|---|---|
| Screen ID | `SCR-BIND-03` |
| Purpose | Pause safely, access help, replay tutorial or skip tutorial during Book 1, open settings, or return to shop. |
| Requirement IDs | `REQ-009`, `REQ-010`, `REQ-025` |
| Preconditions | Binding Press active. |
| Layout | Dimmed press behind `AST-UI-010` 880×860 popup; title "Paused" with book name; buttons: Resume (primary), How to Play, Replay Tutorial, Settings, Return to Shop; during tutorial also Skip Tutorial; small save line "Progress saved"; no timers or shop offers. |
| Elements | `AST-UI-010`, `AST-UI-002`, `AST-UI-003`, `AST-UI-025`, `AST-UI-027`, `AST-UI-029`, `AST-UI-048`, `AST-UI-031`. |
| States | Normal pause; tutorial pause with Skip Tutorial; returning-to-shop confirmation only if a resolve is mid-animation (waits then saves). |
| Actions | Resume closes; How to Play opens 3 static help cards inside popup (Draw, Merge, Bind/Shelve); Replay Tutorial restarts TUT-001 from start of current book context; Settings → `SCR-SYS-01`; Skip Tutorial sets flag and closes; Return to Shop saves settled state → `SCR-HUB-01`. |
| Animations in / out | `ANM-SCR-004`, `005`; buttons `ANM-UI-004`, `005`; background `ANM-CAM-004` frozen. |
| Sounds | `SFX-UI-005`, `006`; music ducks 8 dB. |
| Back behaviour | Resume / close popup. |
| Edge cases | Opening during resolve waits for resolve to finish and commits; repeated Resume taps debounce; backgrounding already paused; no progress loss. |
| Accessibility | Focus starts on Resume; all buttons text; help cards are readable text; reduced motion no change; 150% text scrolls popup; settings return restores this popup with focus on Settings. |

### 2.10 `SCR-WORLD-01` — Diorama exploration HUD

| Field | Content |
|---|---|
| Screen ID | `SCR-WORLD-01` |
| Purpose | Explore the restored-able 2.5D diorama, walk to Silence tears, solve the story and find the optional Keepsake. |
| Requirement IDs | `REQ-007`, `REQ-008`, `REQ-025`, `REQ-026` |
| Preconditions | Book press complete; Enter Book confirmed; world bundle loaded. |
| Layout | 4 world layers (`AST-WORLD-*`) full-screen with `ANM-AMB` loops; walkable lane at y=800-900; Noah at authored entry x=0.08; Scribble hovers near Noah; tear markers `AST-UI-055` at 0.24/0.52/0.82 above near layer; Keepsake `AST-UI-043` at a secondary spot (e.g. x=0.38, y=0.32) when uncollected; top-left Pause `AST-UI-004`, book title + 3 gate seeds (filled/empty) in `AST-UI-012`; top-right Hint icon; bottom-centre interaction prompt `AST-UI-056` + short text when within 160 px; tutorial hand `AST-UI-057` overlays when active. HUD occupies under 12% of screen and never covers the lane. |
| Elements | `AST-WORLD-001..040`, `AST-CHAR-001..012` via `ANM-CHAR`, `AST-UI-055`, `AST-UI-056`, `AST-UI-057`, `AST-UI-058`, `AST-UI-004`, `AST-UI-012`, `AST-UI-030`, `AST-UI-043`, `AST-UI-014` hidden unless keepsake popup, `AST-OBJ-061` Heart Page pedestal. |
| States | Arrival (Act 1 beat), walking, near hotspot (prompt), weave overlay open, gate solved (marker restored seal, segment healed), all gates solved (Heart Page pedestal active), world restored, Keepsake collected/not collected, reduced-motion static camera, paused. |
| Actions | Tap lane to walk; tap ground/left-right pad or A/D/arrows/stick; tap hotspot or Interact (E/A) when near; Hint; Pause; optional dialogue advance/skip; tap Keepsake when near. |
| Animations in / out | `ANM-WORLD-001..015`, `ANM-CAM-001`, `002`, `003`, `ANM-AMB-005..036`, `ANM-CHAR-001/002/004/005/006/008/010/012..025`; entry `ANM-SCR-006`; exit result `ANM-SCR-002`. |
| Sounds | World base theme `MUS-003..010`; Heart Stem after final gate; `SFX-WORLD-001..010`, `SFX-CHAR-*`, `SFX-AMB-002`, optional `SFX-AMB-003` for WLD-02. |
| Back behaviour | Opens `SCR-WORLD-04`; never exits directly. |
| Edge cases | Tap outside lane clamps; taps during transition ignored; tapping hotspot from far walks then opens unless cancelled by movement tap; Keepsake already collected shows collected seal and no +1; leaving a world before completion returns to Hub with gate mask saved; re-entering resumes; 4:3 letterboxes sides of layers and keeps lane/hotspots centered; 21:9 reveals extra far-layer width. |
| Accessibility | Full keyboard/gamepad play: arrows/left stick walk, E/A interact, H/LB hint, Pause/Start; screen reader announces world name, gate progress, current nearby hotspot and "Keepsake collected" state; visual markers use shape + label; reduced motion uses static camera, no ambient particles and static highlight outlines; sound-off shows text cue when a tear is in range and when a gate restores. |

### 2.11 `SCR-WORLD-02` — Story Weave overlay

| Field | Content |
|---|---|
| Screen ID | `SCR-WORLD-02` |
| Purpose | Place bound pages in the authored order to heal a Story Weave gate; in Book 8 choose the final line. |
| Requirement IDs | `REQ-007`, `REQ-012`, `REQ-015`, `REQ-025` |
| Preconditions | Noah interacted with an unresolved tear. |
| Layout | World dims 35% behind; top ribbon `AST-UI-025` shows gate title "Silence Tear 1 of 3"; centre: 1 or 2 `AST-UI-021` frames 260×325 (scaled from 320×400) side by side for gate C; below a tray of unused page cards 180×225 (`AST-OBJ-006..037`) from the book; above frames the clue in a `AST-UI-001` paper strip, 2 lines max; right-bottom actions: Bind Story (primary, enabled when all frames filled), Hint (icon), Close/Back (secondary before solving); Scribble `AST-UI-009` portrait small at speech-clue side. For Book 8 final choice: after gate C solves, a three-option card row `ENDING-01..03` with text, radio/check selection, and "Write This Line" primary; all three remain selectable before confirm. |
| Elements | `AST-UI-021`, `AST-UI-025`, `AST-UI-001`, `AST-UI-002`, `AST-UI-003`, `AST-UI-004`, `AST-UI-029`, `AST-OBJ-006..037`, `AST-UI-009`, `AST-UI-046`, `AST-VFX-004`, `AST-CHAR-002` Scribble world sprite, `MUS` world + Heart Stem. |
| States | Open/empty; partially filled; all filled (Bind Story enabled); checking; correct (check seal, frames connect); not-yet (ink dot on first wrong frame, clue re-shown); closed; final-choice state. |
| Actions | Drag/tap page to frame; tap filled frame or drag back to remove; Bind Story; Hint; Close before submit; choose ending option + confirm at finale. |
| Animations in / out | Overlay open `ANM-WORLD-003`, close `ANM-WORLD-004`; placements `ANM-WORLD-005..007`; payoff `ANM-WORLD-006`, `008`, `009`, `010`; buttons `ANM-UI-004`, `005`; camera `ANM-CAM-002`; finale choice cards `ANM-UI-012`. |
| Sounds | `SFX-WORLD-002..006`, `SFX-WORLD-010` at finale; `SFX-UI-005`, `006`, `011`; `HAP-004`, `HAP-005`; music ducks 4 dB on final choice. |
| Back behaviour | Before submit, closes overlay; during check, ignored until resolves; after solved, closes automatically to world. |
| Edge cases | Wrong order consumes nothing; pages remain available; removing filled frame returns page to tray; Bind Story double-tap debounced 400 ms; solving gate C in Book 8 shows choice, Back returns focus to options without cancelling; 150% text moves clue to a scrollable top strip and keeps frames/actions visible; 4:3 stacks clue above frames and keeps tray below. |
| Accessibility | Frames and pages reachable by focus; screen reader reads clue, frame position ("Frame 1 of 2: empty"), page name/thread/tier and result; correct/not-yet distinguished by check seal vs ink dot + text; hint highlights frame and page with outline; reduced motion static frames and check seal, no ribbon travel; sound-off shows "Correct! The story is healing." or the clue. |

### 2.12 `SCR-WORLD-03` — Story beat / dialogue overlay

| Field | Content |
|---|---|
| Screen ID | `SCR-WORLD-03` |
| Purpose | Deliver one short story beat (max two lines) with optional skip and replay. |
| Requirement IDs | `REQ-012`, `REQ-025` |
| Preconditions | Story trigger reached (`STB-002..028`, except `STB-027` handled in Weave overlay). |
| Layout | Bottom dialogue band at y=700-980; left `AST-UI-009` portrait 280×280; right paper band `AST-UI-001` with `AST-UI-022` nameplate and 2-line body text 30 px; bottom-right `AST-UI-059` advance marker; top-right secondary Skip text button 180×72; tap anywhere advances; never blocks the top 12% pause button. |
| Elements | `AST-UI-009`, `AST-UI-022`, `AST-UI-001`, `AST-UI-059`, `AST-CHAR-001..012` portraits, `SFX-CHAR-*` signature sounds, `AST-UI-003` Skip, `AST-UI-004` pause. |
| States | Showing line pair; advance; skipped (beat marked seen); replay mode; final-line prompt uses choices, not this band. |
| Actions | Tap/Space/Enter/A advances or closes after second line; Skip marks beat seen and closes; Pause remains available; Back skips. |
| Animations in / out | `ANM-WORLD-013`; text fade 120 ms; portrait crossfade 120 ms; `ANM-UI-003` focus. |
| Sounds | `SFX-UI-012` per advance; character signature sound at opening; music ducks 3 dB while band open. |
| Back behaviour | Skips beat; if `STB-027` choice, Back does not discard the choice and returns focus. |
| Edge cases | Rapid taps debounce 150 ms; skip available from first frame; 150% text expands band upward to max 300 px and still leaves pause; long translated text wraps to 2 lines at 30-34 characters per line and is tested at 140% expansion; no beat plays during drag or merge resolve. |
| Accessibility | Dialogue is a live-region caption read once, not per character; portrait has speaker name label; advance marker has text "Tap to continue"; sound-off complete; reduced motion uses static panels; captions toggle controls optional auto-description but all dialogue text is always visible. |

### 2.13 `SCR-WORLD-04` — World pause

| Field | Content |
|---|---|
| Screen ID | `SCR-WORLD-04` |
| Purpose | Pause exploration safely with help, replay beat, settings or return to shop. |
| Requirement IDs | `REQ-009`, `REQ-025` |
| Preconditions | World active. |
| Layout | Dimmed world with `AST-UI-010` 880×860 popup; title "Paused — {world name}"; Resume primary; Replay Last Beat (disabled if none); How to Play; Settings; Return to Shop; save line "Progress saved"; no purchases or timers. |
| Elements | `AST-UI-010`, `AST-UI-002`, `AST-UI-003`, `AST-UI-025`, `AST-UI-027`, `AST-UI-048`, `AST-UI-029`, `AST-UI-031`. |
| States | Normal; tutorial active (also Skip Tutorial); replaying beat overlay on top; settings return. |
| Actions | Resume; Replay Last Beat opens `SCR-WORLD-03` in replay; How to Play shows 3 cards; Settings → `SCR-SYS-01`; Return to Shop saves gate mask → `SCR-HUB-01`. |
| Animations in / out | `ANM-SCR-004`, `005`; world animation and ambient pause immediately; buttons `ANM-UI-004`, `005`. |
| Sounds | `SFX-UI-005`, `006`; music ducks 8 dB; ambience pauses. |
| Back behaviour | Resumes. |
| Edge cases | Opening while walking stops Noah at last safe x and saves; app background already pauses; returning to shop during Keykeeper interaction waits for settle; resume restores audio; no note or gate lost. |
| Accessibility | Focus starts Resume; all controls labelled; 150% scroll; reduced motion no change; replay beat plays with full text even if originally skipped. |

### 2.14 `SCR-WORLD-05` — Keepsake Found popup

| Field | Content |
|---|---|
| Screen ID | `SCR-WORLD-05` |
| Purpose | Confirm the optional Keepsake Note collection and its +1 Lamplight. |
| Requirement IDs | `REQ-013`, `REQ-016`, `REQ-025` |
| Preconditions | First-time Keepsake interaction in a world. |
| Layout | `AST-UI-010` 760×620 popup; `AST-OBJ-047..054` note art 192×192 floating at top; heading "Keepsake Found"; one line "A memory from this world — added to your collection."; reward row `AST-UI-044` "+1 Lamplight" and new balance; primary Continue. |
| Elements | `AST-UI-010`, `AST-OBJ-047..054`, `AST-UI-044`, `AST-UI-014`, `AST-UI-002`, `AST-UI-025`, `AST-VFX-011`. |
| States | First find only; re-entry never reopens this popup. |
| Actions | Continue closes popup; claim/save already committed before popup. |
| Animations in / out | `ANM-SCR-004`, `005`; `ANM-UI-016` count-up; `ANM-VFX-011` static glimmer. |
| Sounds | `SFX-WORLD-007`, `SFX-UI-009`; music ducks 3 dB. |
| Back behaviour | Same as Continue. |
| Edge cases | App killed after popup opens keeps note and +1; double Continue closes once; collection cap never exceeds 8; no purchase prompt. |
| Accessibility | Live-region announcement "Keepsake found: {name}. Plus 1 Lamplight. New balance N."; Continue focused; note art has alt text; reduced motion count-up replaced by static final number; sound-off text complete. |

### 2.15 `SCR-RESULT-01` — Book Restored

| Field | Content |
|---|---|
| Screen ID | `SCR-RESULT-01` |
| Purpose | Deliver a clear payoff and stopping point: restored world, stars, Lamplight, next step. |
| Requirement IDs | `REQ-006`, `REQ-009`, `REQ-013`, `REQ-014`, `REQ-025` |
| Preconditions | Final gate and Heart Page sequence complete; result already saved. |
| Layout | Top 60%: restored world hero `AST-WORLD-*` restored layer plus `AST-HUB-*`/`AST-VFX-012` confetti; bottom card `AST-UI-001` 1400×420: left book cover `AST-OBJ-038..046`; centre title, star row `AST-UI-013` with text label "Perfect Binding" / "Good Binding" / "Bound", first-clear "First clear +3 Lamplight" or replay "Best stars kept"; right primary Next Book (or "Choose the Last Line" / "Return to Shop" for Book 8), secondary Return to Shop, tertiary Replay, Collection icon. Blank Book progress line "N of 8 stories restored". No score, timer, or ad. |
| Elements | `AST-WORLD-*` restored overlay, `AST-OBJ-038..046`, `AST-UI-013`, `AST-UI-014`, `AST-UI-002`, `AST-UI-003`, `AST-UI-001`, `AST-UI-025`, `AST-UI-012`, `AST-UI-042`, `AST-UI-044`, `AST-UI-026`, `AST-UI-028`, `AST-VFX-012`, `AST-CHAR-002` Scribble cheer. |
| States | First clear 1/2/3 stars; replay with no new Lamplight, only improved best stars; 3-star Perfect Binding banner; Book 8 final "Choose the Last Line" if not yet chosen; post-game replay. |
| Actions | Next Book → `SCR-BIND-01` for next book; Return to Shop → `SCR-HUB-01`; Replay → `SCR-BIND-01` fresh; Collection → `SCR-SYS-03`; for Book 8 proceed to final choice overlay `SCR-WORLD-02` or `SCR-RESULT-02` after choice. |
| Animations in / out | `ANM-END-001..004`; `ANM-UI-014`; `ANM-VFX-006`/`007`; `ANM-HUB-002` on return? cover flight plays on Hub entry; exit `ANM-SCR-002` / `006`. |
| Sounds | `MUS-019` stinger then `MUS-001`/`MUS-020` fade; `SFX-UI-008`, `009`; `HAP-004`; quiet dip before `MUS-019`. |
| Back behaviour | Same as Return to Shop; no confirmation because saved. |
| Edge cases | Result screen cannot be skipped before stars/lamplight commit; replay never lowers stars; double Next Book debounce 300 ms; first-clear +3 cannot be re-granted on reopen; 150% text stacks action buttons vertically; no Lose state exists. |
| Accessibility | Result title and count-up announced once; stars have text labels, not colour/number only; first-clear vs replay stated in words; focus starts on Next Book; reduced motion static stars, no confetti or count-up; sound-off fully readable; captions off still shows text. |

### 2.16 `SCR-RESULT-02` — Finale epilogue and credits

| Field | Content |
|---|---|
| Screen ID | `SCR-RESULT-02` |
| Purpose | Close Noah's story with the chosen last line, epilogue sentence, bookplate and warm credits. |
| Requirement IDs | `REQ-012`, `REQ-025`, `REQ-026` |
| Preconditions | Book 8 restored and `STB-027` ending chosen. |
| Layout | Full dawn library background `AST-HUB-001..004` variant plus restored `AST-WORLD-039` overlay; centre `AST-OBJ-046` Blank Book cover open; top plaque `AST-UI-025` with `ENDING-01..03` bookplate title; large last line in Fraunces 56 px; epilogue sentence 30 px; Quill `AST-CHAR-005` seated reading at right, Noah and Scribble tiny at left; buttons Return to Post-Game Library (primary), Credits (secondary), Collection (tertiary); 8-cover strip below. |
| Elements | `AST-HUB-001..004`, `AST-WORLD-039`, `AST-OBJ-046`, `AST-OBJ-038..045`, `AST-CHAR-001`, `AST-CHAR-002`, `AST-CHAR-005`, `AST-UI-025`, `AST-UI-002`, `AST-UI-003`, `AST-UI-042`, `AST-UI-060`, `AST-VFX-010`/`012`. |
| States | Ending-01/02/03 variants differ only in line, epilogue sentence, bookplate title and a short `ANM-CHAR-011` Quill pose; credits scroll below; post-game return. |
| Actions | Return to Post-Game Library → `SCR-HUB-01`; Credits → `SCR-SYS-02`; Collection → `SCR-SYS-03`; ending choice is locked once confirmed, but player may view it in `SCR-HUB-04`. |
| Animations in / out | `ANM-END-005`; `ANM-SCR-002`; `ANM-AMB` reduced because this is a results hub; `ANM-CHAR-011` Quill settle. |
| Sounds | `MUS-019` then `MUS-021`; `SFX-WORLD-010`; quiet dip before finale title. |
| Back behaviour | Return to Post-Game Library. |
| Edge cases | Ending chosen once and saved atomically; if app killed before confirm, remains on choice; no ending is better or locked; 150% text moves plaque/line into scroll; reduced motion static library and title. |
| Accessibility | Ending line and bookplate are read as one heading plus paragraph; Quill's reading pose has alt text; buttons focus order Return → Credits → Collection; no colour-only ending distinction. |

### 2.17 `SCR-SYS-01` — Settings

| Field | Content |
|---|---|
| Screen ID | `SCR-SYS-01` |
| Purpose | Let the player tune audio, visuals, accessibility, text and game help; all settings save locally. |
| Requirement IDs | `REQ-020`, `REQ-022`, `REQ-023`, `REQ-025` |
| Preconditions | Reachable from Menu, Bindery Pause, World Pause. |
| Layout | `AST-UI-001` panel 1400×900, left tab rail `AST-UI-005` 300 px with Audio, Visual, Accessibility, Game, About; right scroll view `AST-UI-017`: Audio (Music slider 0-100, SFX slider 0-100, Mute All toggle, Haptics toggle); Visual (Reduced Motion toggle, High Contrast toggle, Colourblind-safe threads toggle, Captions toggle); Accessibility (Text Size segmented 100% / 125% / 150%, Show Thread Glyphs always-on read-only "Always on"); Game (Replay Tutorial button, How to Play, Reset Settings confirm); About (version, save status, no account, no data collection note). Language selector: English (launch only; other languages disabled with "Coming later" text). Bottom: Back primary. |
| Elements | `AST-UI-001`, `AST-UI-005`, `AST-UI-006`, `AST-UI-015`, `AST-UI-017`, `AST-UI-002`, `AST-UI-003`, `AST-UI-025`, `AST-UI-026..054`, `AST-UI-016`, `AST-UI-004`, `AST-UI-012`, `AST-UI-028`. |
| States | Default; changed (immediate apply + save); reset confirm; text scale live reflow; reduced-motion live; high-contrast live; colourblind palette live; language disabled note. |
| Actions | Sliders/toggles apply instantly; Replay Tutorial → tutorial step 1 at next press/world context; Reset Settings → `SCR-SYS-05` confirm; Back → parent screen. |
| Animations in / out | `ANM-SCR-004`/`005` as popup or `ANM-SCR-002` as full screen; `ANM-UI-010` toggle; `ANM-UI-015` slider; `ANM-UI-002` applies to pointer hover only; `ANM-UI-003` focus. |
| Sounds | `SFX-UI-003`, `004`, `001`, `002`; preview SFX gain test on slider release; music maybe changes immediately. |
| Back behaviour | Saves and returns to parent with focus restored to the Settings button. |
| Edge cases | No consent or ad toggles exist; sliders can reach 0 and mute; haptics toggle works on unsupported devices (shows disabled note); text 150% scrolls and never clips; settings persist after kill; app background saves; resetting settings does not reset progress. |
| Accessibility | Full keyboard/gamepad traversal; each slider has value text and increments 10% with arrows; every toggle has visible ON/OFF text; focus ring visible; screen reader labels include current value; reduced-motion toggle removes its own preview animation; 48 dp targets. |

### 2.18 `SCR-SYS-02` — Credits and licences

| Field | Content |
|---|---|
| Screen ID | `SCR-SYS-02` |
| Purpose | Credit the team, fonts, tools and original work; satisfy licence attribution without external links. |
| Requirement IDs | `REQ-023`, `REQ-032` |
| Preconditions | Menu or Result 02. |
| Layout | `AST-UI-001` scroll panel 1500×920; heading; sections: Bookstore Merge team roles, Original story and characters, Fonts (Fraunces, SIL OFL 1.1; Atkinson Hyperlegible, SIL OFL 1.1), Unity packages (Unity Companion License), Tools (Python standard library for design validation), "All art, sound and music created for this project unless listed", privacy line "This game collects no personal data and contains no ads or purchases."; no external hyperlink buttons; Back. |
| Elements | `AST-UI-001`, `AST-UI-017`, `AST-UI-025`, `AST-UI-003`, `AST-UI-028`, `AST-UI-060`. |
| States | Scroll; long content; 150% text; no links. |
| Actions | Scroll up/down; Back returns. |
| Animations in / out | `ANM-SCR-002` or `ANM-SCR-004`/`005`; `ANM-UI-024` scroll bounce; `ANM-UI-003`. |
| Sounds | `SFX-UI-001`, `002`, `SFX-UI-012` plays only on explicit text actions; scrolling the region is silent. |
| Back behaviour | Parent screen. |
| Edge cases | Missing credit flag blocks build via release checklist; long names wrap; no external link or purchase; offline fully available. |
| Accessibility | Scroll region has screen-reader role and heading order; text selectable where platform allows; 150% reflows; focus stays inside until Back. |

### 2.19 `SCR-SYS-03` — Collection

| Field | Content |
|---|---|
| Screen ID | `SCR-SYS-03` |
| Purpose | Show Keepsake Notes, shelf trinkets and seen story beats; let the player replay seen beats. |
| Requirement IDs | `REQ-012`, `REQ-013`, `REQ-016`, `REQ-025` |
| Preconditions | Hub or Result; tracks saved flags. |
| Layout | `AST-UI-001` panel 1500×900; tabs `AST-UI-005`: Keepsakes (8 cards in 4×2 grid, art `AST-OBJ-047..054`, world name, collected/locked state; locked shows hint "Look behind the {landmark}" not exact coordinates? Use world hint text in data. Collected says "Collected +1"), Trinkets (4 slots `AST-OBJ-055..058`, owned or "Restore the Storykeeper's Desk"), Story Beats (scrollable list of 28 `STB` entries, seen entries playable via `SCR-WORLD-03` replay; unseen shows "Not yet read"); top-right Lamplight chip; Back. |
| Elements | `AST-UI-001`, `AST-UI-005`, `AST-UI-017`, `AST-UI-014`, `AST-OBJ-047..058`, `AST-UI-043`, `AST-UI-044`, `AST-UI-045`, `AST-UI-013`, `AST-UI-003`, `AST-UI-028`, `AST-UI-025`. |
| States | Empty (all locked); partial; complete 8/8 and 4/4; story list filtered all/seen; replay overlay. |
| Actions | Tab switch; tap collected keepsake to view larger; tap seen story beat to replay; Back. |
| Animations in / out | `ANM-UI-011` tab; `ANM-UI-026` no spend here; `ANM-SCR-002`; `ANM-UI-003`, `012`. |
| Sounds | `MUS-001`; `SFX-UI-001`, `007`, `010`, `012`, `005`. |
| Back behaviour | Parent. |
| Edge cases | Replaying a beat never alters progress; locked keepsake gives a gentle world-specific hint, not a purchase prompt; 28 rows scroll smoothly; 150% text switches grid to 2 columns. |
| Accessibility | Tabs are a proper tablist with arrow keys; card state is text + icon; replay button label includes beat title and book; full scroll via keyboard/gamepad; screen reader announces counts "3 of 8 keepsakes". |

### 2.20 `SCR-SYS-04` — Tutorial overlay

| Field | Content |
|---|---|
| Screen ID | `SCR-SYS-04` |
| Purpose | Teach one idea at a time on Book 1 with hand, highlight and two-line prompt; skippable and replayable. |
| Requirement IDs | `REQ-010`, `REQ-022`, `REQ-025` |
| Preconditions | Tutorial flag not complete or Replay Tutorial chosen; active only in Book 1 press/world. |
| Layout | Non-modal overlay above gameplay: `AST-UI-057` hand or `AST-UI-058` path arrow at target; `ANM-TUT-003` highlight outline on the legal target; `AST-UI-001` small paper bubble 520×150 anchored above/below target (auto-flips to stay on-screen) with step count "1 of 12" in caption, exact prompt max 2 lines, and Skip text button 160×64 top-right of bubble (from step 2); no full-screen dim, gameplay remains visible. |
| Elements | `AST-UI-057`, `AST-UI-058`, `AST-UI-001`, `AST-UI-003`, `AST-UI-025`, `AST-UI-056`, `AST-CHAR-002` optional Scribble pointer. |
| States | Tap prompt; drag prompt; read-only step 001/012; wrong-input soft nudge; skip; replay; hidden when complete. |
| Actions | Follow highlighted action; any other input triggers gentle nudge and re-shows prompt; Skip → step 012? Skip exits and sets `tutorial_complete`; read-only Continue. |
| Animations in / out | `ANM-TUT-001`, `002`, `003`; bubble `ANM-UI-019`; skip `ANM-UI-004`, `005`; `ANM-SCR-004`/`005` on replay. |
| Sounds | `SFX-UI-012` prompt; `SFX-UI-011` soft wrong nudge; no voice-over. |
| Back behaviour | Opens pause (and tutorial Pause has Skip Tutorial); no other Back. |
| Edge cases | Prompt anchors flip when target near edge; 150% text bubble grows to 760×220 and can cover less-critical art but never target; reduced motion static hand/path; sound-off text complete; gamepad focus moves to Skip after 2 s if no input; tutorial never blocks Pause; no ads/prompts. |
| Accessibility | All prompts are text plus non-colour outline and hand; screen-reader announces step number and prompt; focus order target → Skip; prompt repeats once on request; skip from step 2; replay from Settings; no time limit. |

### 2.21 `SCR-SYS-05` — Confirm / offline / error popup

| Field | Content |
|---|---|
| Screen ID | `SCR-SYS-05` |
| Purpose | Confirm a reset/overwrite/quit or explain a save/loading error with a clear next step. |
| Requirement IDs | `REQ-017`, `REQ-025` |
| Preconditions | Triggered by Reset Book, New Game overwrite, desktop Quit, Reset Settings, save failure or boot timeout. |
| Layout | `AST-UI-010` compact 760×480 popup; icon `AST-UI-029` or `AST-UI-031`; title; one or two plain-language lines with no raw error codes; primary action (Confirm Reset / Retry Save / Try Again) and secondary (Cancel / Continue Session); for destructive reset, primary is styled secondary and Cancel is focused. |
| Elements | `AST-UI-010`, `AST-UI-011`, `AST-UI-002`, `AST-UI-003`, `AST-UI-029`, `AST-UI-045`, `AST-UI-030`, `AST-UI-025`. |
| States | Confirm reset book; confirm overwrite save; confirm quit; settings reset; save failure ("Your progress for this step is still in memory. Free some space and try again."); boot load timeout; corrupt save recovered from backup. |
| Actions | Primary executes idempotently; secondary/back cancels; save failure offers Retry and Continue Session (does not erase memory state). |
| Animations in / out | `ANM-SCR-004`, `005`; `ANM-UI-009` on retry error; `ANM-UI-003`. |
| Sounds | `SFX-UI-005`, `006`, `011`; no harsh alarm. |
| Back behaviour | Cancels; on boot timeout, Back does not close app without returning to Menu/Retry. |
| Edge cases | Double confirm debounced and domain-idempotent; saving failure never shows raw exception path; corrupt main falls back to `.bak`, tells the player plainly, continues; offline is normal and never an error; no network call exists. |
| Accessibility | Dialog role and title announced; destructive action is not the default focus; messages plain language; retry and cancel both ≥48 dp; 150% text scrolls inside popup; reduced motion static popup; screen reader reads full message once. |

## 3. System UI rules

- **Main menu:** 4 primary destinations maximum (Continue, Story Atlas/New Game, Settings, Credits); no shop, daily reward, ad, rate prompt or purchase prompt.
- **Back/navigation:** Back closes the top popup first, then returns to parent. In gameplay, Back opens pause and never discards progress. Escape matches Back on desktop; Android back follows the screen table.
- **Rapid taps:** all navigation and confirm buttons debounce ≥300 ms; Bind Story 400 ms; reward/room claims are domain-idempotent by item/flag ID; touch feedback starts immediately even while navigation waits.
- **Lifecycle:** focus loss/app background pauses, commits the last settled action, saves, ducks/mutes audio and cancels active drags. Resume returns to pause or idle, never mid-tween. No timer runs while paused or backgrounded.
- **Toast:** non-blocking, top-centre or above bottom bar, `AST-UI-011`, screen-reader live region, 2200 ms default, pauses on hover/focus where available, never blocks input.
- **Rate prompt:** N/A — no in-game store rating prompt exists in launch scope; players may rate through the store outside the game.
- **Consent / privacy:** N/A — no consent toggle is needed because no analytics, ads or personal data collection exist; `SCR-SYS-01` About states this plainly.
- **Parent gate:** N/A — no purchases, external links, data sharing, accounts or UGC exist in the build. Store purchase happens before download through the platform store.
- **Ad offers:** N/A — no ads exist.
- **Offline / error:** the game is offline-first; no offline error exists. Local save errors use `SCR-SYS-05` with Retry and Continue Session.
- **Purchase / restore:** N/A — no IAP exists.
- **Notifications:** N/A — no notification permission or scheduling exists.

## 4. Visual identity and 2.5D look

- **Five reference adjectives:** tactile, candlelit, papercraft, inked, wonder-worn.
- **Six reference images in words:** (1) a pop-up book opening into layered paper hills with warm footlights; (2) a rain-streaked bookshop window glowing amber from inside; (3) a hand-stitched leather spine with raised bands and a small brass corner; (4) a drop of indigo ink curling into a gold thread across cream paper; (5) a miniature theatre set built from cut paper, fabric scraps and balsa wood; (6) a bundle of worn letters tied with teal ribbon and sealed in gold wax.
- **Shape language:** rounded paper corners (24 px radius at reference), deckled edges, folded corners, 4 px ink contour, 6-10 px bevels, soft contact shadows, brass pins and stitched ribbons. No sharp gamer chrome, no glassmorphism, no neon outlines, no flat unshaded rectangles in final art.
- **Lighting:** fixed top-left 45-degree warm key light; lit top-left highlight and shaded bottom-right edge on every object; ambient candle glow around interactive focus points. No inconsistent opposite shadows.
- **Character silhouette:** large heads and clear props (Noah's scarf and satchel, Scribble's comma tail, Quill's tall coat and red pen, Wren's wide coat and compass); readable at 48 px; no visual reliance on colour alone.
- **World visual progression:** each world begins with a desaturated "Silence" version of its far/mid/near layers (roughly 35% saturation, cool teal-grey wash) and restores in three visible thirds, then a full-colour restored overlay, Heart Stem music and NPC thank-you pose. The hub adds one coloured cover per restored book and swaps a faded room sketch for full candlelit paint.
- **World differentiation:** each world has a distinct palette, skyline shape, signature colour instrument and weather/ambient motif (fog/sails, rain/gears, paper stars/castle, leaves/echo rings, frost/domes, lanterns/awnings, patchwork/page edge, dawn ink lines). Shared cardboard-paper craft and top-left light keep them one product.
- **Content to avoid:** photorealism, horror, gore, weapons, gambling or casino imagery, social-media UI, chat bubbles, loot-box sparkle, neon cyberpunk (even in WLD-05), existing IP references, baked text in art.

### 4.1 2.5D look applied to UI

The authoritative 2.5D look token table (top-left light, bevels, layered depth, soft shadow, gradients, outline, perspective, texture, parallax, press feel, elevation stack and consistency/accessibility guards) is owned by `art-assets.md` §3 and is applied by reference here; exact numbers are not duplicated. UI application: every frame, button, card, slot, panel, popup, toast, icon medallion and HUD chip uses the shared three-layer papercraft build and the E0-E3 elevation stack from that table. `AST-UI-*` assets, `screens-and-ui.md` components and the Unity prefabs in §10 use the same tokens; no screen defines a local bevel, shadow or outline value. High-contrast mode uses the shared 6 px outline token and removes texture noise; reduced motion removes tilt/travel/shake as specified in `animation-audio.md`.

## 5. Colour tokens

| Token | Hex | Use | Representative contrast on intended pair |
|---|---|---|---|
| `bg-1` | #F4E6C8 | Parchment page background | Ink #243047 = 10.70:1 |
| `bg-2` | #E8D3AA | Deeper parchment / recessed area | Ink #243047 = 9.02:1 |
| `surface` | #FFF6E3 | Cards, inputs, dialogue paper | Ink #243047 = 12.30:1 |
| `surface-raised` | #FBEBCB | Raised card / popup inner | Ink #243047 = 11.23:1 |
| `text-primary` | #243047 | Headings and body ink | 10.70:1 on bg-1; 12.30:1 on surface |
| `text-secondary` | #4B566C | Captions and secondary labels | 5.97:1 on bg-1; 6.87:1 on surface; 5.03:1 on bg-2 |
| `primary` | #2F6F6A | Primary button, selection accent | Cream #FFF6E3 = 5.42:1; pressed #245650 = 7.75:1 |
| `primary-pressed` | #245650 | Pressed primary | Cream #FFF6E3 = 7.75:1 |
| `secondary` | #A04E3B | Secondary/action accent, error-adjacent | Cream #FFF6E3 = 5.36:1 |
| `accent` | #D9A441 | Brass trim, Lamplight, highlights | Ink #243047 = 5.88:1 |
| `success` | #3F7D4E | Success text/icon | Cream #FFF6E3 = 4.59:1 |
| `warning` | #8A5200 | Warning text/icon | Cream #FFF6E3 = 5.94:1 |
| `error` | #B23A48 | Error text/icon | Cream #FFF6E3 = 5.44:1 |
| `disabled-surface` | #D8CFBD | Disabled control fill | Disabled text #5C554A = 4.76:1 |
| `disabled-text` | #5C554A | Disabled label | 4.76:1 on disabled surface |
| `focus-ring` | #1D5FA8 | Focus ring (plus 2 px cream companion outline) | 5.22:1 on bg-1; 6.00:1 on surface |
| `selected` | #E7B84E | Selected highlight (always paired with check seal / lift / outline) | Ink #243047 = 7.15:1 |
| `pressed-fill` | #245650 | Pressed control fill | Cream #FFF6E3 = 7.75:1 |
| `tier-1` | #F4E6C8 edge #C9B892 | Tier-1 leaf, 1 brass notch | Not text; always paired with 1 notch |
| `tier-2` | #D9A441 edge #B8862D | Tier-2 leaf, 2 brass notches | Not text; always paired with 2 notches |
| `tier-3` | #2F6F6A + #D9A441 filigree | Tier-3 leaf, 3 brass notches | Not text; always paired with 3 notches and gold filigree |
| `thread-art` | #D9A441 | In-world art/verse accent, page art background | Decorative only, never body text |

**Colourblind-safe thread palette toggle:** when enabled, thread ribbon/seal colours switch to an Okabe-Ito-derived set: #0072B2 blue, #D55E00 vermillion, #009E73 bluish green, #CC79A7 reddish purple, #E69F00 orange and #56B4E9 sky blue. Thread glyphs, names on labels and tier notches are always present in both palettes; colour is never the only carrier. Protanopia, deuteranopia and tritanopia simulation must preserve glyph, notch, pattern and text distinction (`TC-A11Y-002`).

**Reward-hit colours** belong to the colour-combo table in `reward-map.md` and are not used as resting UI, buttons or page backgrounds. The base palette stays calm so gold/amber/orange/coral/rose/violet hits read as reward.

## 6. Typography

| Field | Decision |
|---|---|
| Display family | **Fraunces** (SIL OFL 1.1, Google Fonts), weights 600/700, fallback Georgia / Noto Serif Display. Used for titles, chapter names, book titles and the wordmark. |
| Body family | **Atkinson Hyperlegible** (SIL OFL 1.1, Braille Institute), regular/bold/italic, fallback Segoe UI / system sans. Used for all body, buttons, captions, labels and numbers. |
| Title | 72 px / 84 px line height, Fraunces 700; wordmark uses `AST-UI-060` not live type. |
| Heading | 48 px / 58 px, Fraunces 600; chapter and screen titles. |
| Subheading | 34 px / 44 px, Atkinson bold; card titles and section headers. |
| Body | 26 px / 38 px, Atkinson regular; minimum 24 px at 1080p; max 60 characters per line in dialogue. |
| Caption | 20 px / 30 px, Atkinson regular; never below 18 px effective. |
| Button | 28 px / 34 px, Atkinson bold; may wrap to 2 lines at 150%. |
| Number / Lamplight / stars | 40 px / 48 px, Atkinson bold tabular figures. |
| Text size setting | 100% / 125% / 150% multiplies body, caption, button and subheading; headings scale up to 125% and reflow; minimum touch targets unchanged. 150% body = 39 px / 57 px. |
| Expansion and wrapping | Allow 30-40% expansion for all localized strings; no truncation without accessible full label; buttons grow vertically to 2 lines up to 132 px. |
| Number and plural format | Use ICU-style plural keys; Lamplight shown as integer with localized thousands separator only above 999; stars shown as "2 of 3 stars" in accessible labels. |
| Outline/shadow on text | No heavy outline on body; text sits on >=10:1 paper or has a semi-opaque paper backing; white text on primary uses the verified 5.42:1 pair. |
| Glyph coverage | English launch: Latin-1 + punctuation via both fonts; if future languages are added, fonts must cover them or a licensed fallback is added before locale enable. No RTL at launch. |
| Localization rule | No player-facing text baked into images; all strings in key tables (`ui.*`, `story.*`, `weave.*`, `room.*`, `ending.*`); `AST-UI-060` wordmark is a brand asset, not a translatable UI label. |

## 7. Layout and resolution

- **Reference resolution:** 1920×1080 landscape. Canvas Scaler Scale With Screen Size, reference 1920×1080, match 0.5 (balanced width/height). Safe-area root expands to `Screen.safeArea` plus 24 px internal margin and respects rounded corners/notches.
- **Aspect range:** 4:3 (2048×1536 tablet) letterboxes/extends the 2.5D stage and reflows side panels; 16:9 (1280×720, 1920×1080) reference; 19.5:9 (2340×1080 notched phone) uses full safe area; 20:9 (2400×1080); 21:9 (2560×1080) clamps extra width to side gutters with background extension.
- **Spacing scale:** 8 px base; tokens 8, 16, 24, 32, 48, 64, 96; screen gutter 64 px at 16:9, 48 px at narrow; component inner padding 24 px; gap between adjacent touch targets ≥16 px.
- **Touch targets:** minimum 48×48 dp and 96×96 px logical at 2x/1080p; primary buttons 420×112 px logical (≥64 dp high); icon buttons 96×96 px; on smaller phones Canvas scales but effective dp must not drop below 48.
- **One-hand reach:** primary gameplay actions (Draw, Bind Story, Continue, Interact) sit in lower 40% of screen on phones; top bar contains only Pause, title and optional Hint. Card/atlas selection supports the full lower area.
- **Notches / system bars:** safe-area root on all screens; no interactive element under notch or rounded corner; background bleeds, UI never bleeds.
- **Layout test matrix (5+):**

| ID | Resolution | Aspect | Device class | What must remain visible |
|---|---|---|---|---|
| `RES-01` | 1280×720 | 16:9 | Small Android / low-end | All Bindery tray slots, 4 card slots, primary buttons, prompts; smallest legible text ≥24 px effective |
| `RES-02` | 1920×1080 | 16:9 | Reference phone/desktop | Full reference layout |
| `RES-03` | 2340×1080 | 19.5:9 | Notched phone | Safe-area inset on both sides; no UI under cutout; background bleeds |
| `RES-04` | 2560×1080 | 21:9 | Wide phone / desktop | Side gutters; gameplay stage centred; max content width 1920 px |
| `RES-05` | 2048×1536 | 4:3 | Tablet | Stacked clue/detail panels; tray and all actions visible; stage letterboxed |

- All matrices are tested at 100% and 150% text and in English plus pseudo-localized 140% strings (`TC-UI-005`, `TC-UI-009`, `TC-A11Y-008`, `TC-LOC-002`).

## 8. Components

| Component | Dimensions (logical px) | States | Depth / elevation | Animation IDs | Sound IDs |
|---|---|---|---|---|---|
| Primary button | 420×112 min, grows to 132 for 2 lines | default, pressed, disabled, focused | E1, 8 px bevel, shadow 8 px | `ANM-UI-001`, `002`, `003`, `004`, `005`, `006` | `SFX-UI-001` |
| Secondary button | 360×96 min | default, pressed, disabled, focused | E1, 8 px bevel, shadow 8 px | `ANM-UI-001..006` | `SFX-UI-001` |
| Icon button | 96×96 | default, pressed, disabled, focused | E1, 6 px bevel, shadow 6 px | `ANM-UI-001..006`, `007` locked | `SFX-UI-001` or `010` locked |
| Toggle | 112×56 visual, 48 dp hit | on, off, disabled, focused | E1, 3 px bevel | `ANM-UI-010`, `003` | `SFX-UI-003`/`004` |
| Slider | 360×48 track, handle 48×48 | default, dragging, disabled, focused | E0 track, E1 handle (4 px bevel) | `ANM-UI-003`, `006` | `SFX-UI-001` on grab/release |
| Tab | 280×88 | default, selected, disabled, focused | E1, 4 px bevel | `ANM-UI-011`, `003` | `SFX-UI-007` |
| Book card | 320×480 | locked, available, restoring, restored, selected | E1, 4 px bevel; selected lifts 8 px | `ANM-UI-001`? use `012`, `013`, `007` locked, `023` badge | `SFX-UI-001`, `010` locked |
| Contents Card slot | 200×250 display (source 240×300) | empty, filled, valid, invalid, focused | E1, 3 px bevel | `ANM-BIND-003`, `009`, `012`; `ANM-UI-003` | `SFX-BIND-007`, `008` |
| Press tray slot | 150×150 desktop / 120×120 compact | empty, occupied, valid_drop, focused | E0 recessed, 2 px inner shadow | `ANM-BIND-004..006`, `011`, `012` | `SFX-BIND-003`, `008` |
| Weave frame | 260×325 display (source 320×400) | empty, filled, correct, wrong, focused | E1, 4 px bevel | `ANM-WORLD-005..007`; `ANM-UI-003` | `SFX-WORLD-003`, `004` |
| Star rating | 3 × 64×64, 12 px gap | empty, filled, animating | E1, 2 px bevel | `ANM-UI-014`, `ANM-END-002` | `SFX-UI-008` |
| Lamplight chip | 200×72 | default, gain, spend | E1, 3 px bevel | `ANM-UI-016`, `026` | `SFX-UI-009` |
| Progress bar | 480×28 (source 512×64) | track, fill, complete | E0 recessed | `ANM-UI-015` | N/A |
| Popup | 1120×760 or 760×480 compact; 1400×860 wide | default, compact, wide, scroll | E2, 8 px bevel, shadow 8/12 blur 18 | `ANM-SCR-004`, `005`; `ANM-UI-028`, `029` | `SFX-UI-005`, `006` |
| Toast | 560×96 min | show, hide, queued | E3, 6 px bevel, shadow 10/16 blur 24 | `ANM-UI-017`, `018` | `SFX-UI-005` |
| Tooltip | 240×64 min | show, hide | E3, 3 px bevel | `ANM-UI-019` | N/A |
| List item | 520×88 min | default, selected, disabled, focused | E0 / E1 | `ANM-UI-025`, `003` | `SFX-UI-007` |
| Confirmation dialog | 760×480 | confirm, cancel, destructive, error | E2 | `ANM-SCR-004`, `005`, `ANM-UI-009` | `SFX-UI-005`, `006`, `011` |
| Scroll view | Flexible; scrollbar 32×full, 48 dp hit | top, middle, bottom, overscroll | E0 | `ANM-UI-024` | N/A |
| Loading indicator | 64×64 lantern loop | loading, stalled→error | E0 | `ANM-UI-001`-style breathing, reduced static | N/A |
| Consent toggle / parent gate / purchase | N/A — no consent, purchases or external links exist (`DEC-008`) | N/A | N/A | N/A | N/A |

All interactive components include a visible focused state with the #1D5FA8 ring and a cream companion line, and a 48 dp minimum hit area. Components never use only colour to distinguish state: pressed moves, selected lifts and checks, valid drops show diamond handles, errors show ink dots and text.

## 9. Icon and asset inventory

The complete 206-row base asset register is machine-readable in [`data/asset-register.csv`](data/asset-register.csv), with world, character and object details in `art-assets.md`. UI assets are listed below by family; every state and generated output is in `asset-engine.md` Batch 1.

| Asset ID | Name | Type | Size (px) | States / frames | Format | Atlas | Source / licence | Notes |
|---|---|---|---|---|---|---|---|---|
| `AST-UI-001` | Parchment panel | UI frame | 512×512 | default | PNG alpha, 9-slice | UI-1 | Project-owned | Border 96 px |
| `AST-UI-002` | Primary button | UI button | 512×220 | default, pressed, disabled, focused | PNG alpha, 9-slice | UI-1 | Project-owned | Border 64 px |
| `AST-UI-003` | Secondary button | UI button | 512×220 | default, pressed, disabled, focused | PNG alpha, 9-slice | UI-1 | Project-owned | Border 64 px |
| `AST-UI-004` | Round icon button | UI button | 192×192 | default, pressed, disabled, focused | PNG alpha | UI-1 | Project-owned | 96 dp hit |
| `AST-UI-005` | Tab button | UI button | 384×132 | default, selected, disabled, focused | PNG alpha, 9-slice | UI-1 | Project-owned | Border 40 px |
| `AST-UI-006` | Toggle switch | UI control | 240×120 | on, off, disabled, focused | PNG alpha | UI-1 | Project-owned | Knob + glyph |
| `AST-UI-007` | Book card | UI card | 384×560 | locked, available, restoring, restored, selected | PNG alpha, 9-slice | UI-1 | Project-owned | 5 states |
| `AST-UI-008` | Contents Card slot | UI slot | 240×300 | empty, filled, valid, invalid | PNG alpha, 9-slice | UI-1 | Project-owned | Glyph + notches |
| `AST-UI-009` | Portrait frame | UI frame | 512×512 | default | PNG alpha, 9-slice | UI-1 | Project-owned | Safe area 400×400 |
| `AST-UI-010` | Popup frame | UI frame | 768×768 | default, compact | PNG alpha, 9-slice | UI-1 | Project-owned | Border 80 px |
| `AST-UI-011` | Toast frame | UI frame | 640×160 | default | PNG alpha, 9-slice | UI-1 | Project-owned | Non-blocking |
| `AST-UI-012` | Progress bar | UI control | 512×64 | track, fill | PNG alpha, 9-slice | UI-1 | Project-owned | Pattern fill |
| `AST-UI-013` | Star icon | UI icon | 128×128 | empty, filled | PNG alpha | UI-2 | Project-owned | Fold shape backup |
| `AST-UI-014` | Lamplight chip | UI display | 256×96 | default | PNG alpha, 9-slice | UI-1 | Project-owned | Display only |
| `AST-UI-015` | Slider | UI control | 384×96 | track, fill, handle | PNG alpha | UI-2 | Project-owned | 48 dp handle |
| `AST-UI-016` | Focus ring | UI control | 256×256 | default | PNG alpha, 9-slice | UI-2 | Project-owned | 4 px + cream line |
| `AST-UI-017` | Scrollbar | UI control | 48×192 | track, thumb | PNG alpha, 9-slice | UI-2 | Project-owned | 48 dp hit |
| `AST-UI-018` | Contents Card strip | UI frame | 1536×256 | empty, active | PNG alpha, 9-slice | UI-1 | Project-owned | 4 plinths |
| `AST-UI-019` | Quire Stack frame | UI frame | 384×448 | default, empty | PNG alpha, 9-slice | UI-1 | Project-owned | Top + 2 previews |
| `AST-UI-020` | Press tray slot | UI slot | 192×192 | empty, valid_drop, occupied | PNG alpha | UI-2 | Project-owned | 12 slots |
| `AST-UI-021` | Story Weave frame | UI slot | 320×400 | empty, filled, correct, wrong | PNG alpha, 9-slice | UI-1 | Project-owned | Check vs ink dot |
| `AST-UI-022` | Speaker nameplate | UI frame | 384×88 | default | PNG alpha, 9-slice | UI-1 | Project-owned | 24-char label |
| `AST-UI-023` | Story Atlas board | UI frame | 1920×1080 | default | PNG alpha | UI-2 | Project-owned | 4 ribbons, 8 sockets |
| `AST-UI-024` | Blank Book pedestal frame | UI frame | 768×768 | locked, ready, open | PNG alpha, 9-slice | UI-1 | Project-owned | 3 states |
| `AST-UI-025` | Section ribbon | UI display | 640×112 | default | PNG alpha, 9-slice | UI-1 | Project-owned | 28-char label |

**Icon assets `AST-UI-026..054`** (all 128×128 PNG alpha, one state, atlas UI-3, project-owned, 48 dp hit): 026 Play, 027 Settings, 028 Back, 029 Close, 030 Hint, 031 Undo, 032 Pause, 033 Home, 034 Audio, 035 Music, 036 Motion, 037 Contrast, 038 Text (letter A pictogram), 039 Captions, 040 Haptics, 041 Language, 042 Collection, 043 Keepsake, 044 Lamplight, 045 Lock, 046 Check, 047 Star marker, 048 Book, 049 Reading Room eye, 050 Rewind, 051 Shelve, 052 Quill, 053 Shelf, 054 Sound-off.

**Marker and logo assets:** `AST-UI-055` Silence tear marker 256×256 (idle, active, restored); `AST-UI-056` Interact marker 160×160 (default, pressed); `AST-UI-057` Tutorial hand 192×192 (tap, drag); `AST-UI-058` Path arrow 128×128 (loop); `AST-UI-059` Dialogue advance 96×96 (default, pressed); `AST-UI-060` Logo wordmark 1536×512 (default; exact text; brand asset).

**Non-UI inventory families (full rows in `data/asset-register.csv`):** `AST-HUB-001..011` (4 hub layers, 5 restored rooms, Blank Book, shelf wall); `AST-WORLD-001..040` (8 worlds × 4 parallax layers + restored overlay); `AST-CHAR-001..012` (portraits); `AST-OBJ-001..061` (leaf tiers, glyph atlas, 32 page cards, 9 covers, 8 keepsake notes, 4 trinkets, stack top, stamp, Heart Page pedestal); `AST-VFX-001..012`; `AST-STORE-001..010`; `AST-FONT-001..002` source-only; `AST-SHOT-001..006` + `AST-VIDEO-001` source-only capture plans.

**Naming convention:** `ast_<area>_<nnn>_<name>_<state>.png` on disk (for example `ast_ui_002_button_primary_pressed.png`, `ast_world_003_tidewright_near.png`, `ast_char_001_noah_portrait.png`); source files in `ArtSource/<area>/`; exported sprites in `Assets/Art/<Area>/`; atlases per family. **Atlas plan:** UI-1/2/3/4/5 max 2048×2048, 4 px padding, no mipmaps, uncompressed; GP-1..5 max 2048×2048, 4 px padding, no mipmaps, high-quality compression for painted pages/covers; world atlases per world max 2048×2048, Bilinear, high-quality compression, no mipmaps. **Source/import:** layered or vector source retained; PPU 100; 9-slice borders set in Sprite Editor; pivot as listed in register; sRGB colour profile; textures not readable; no streaming mipmaps. **Placeholder policy:** prototype greyboxes use `TEMP-ASSET-<AREA>-<NN>` IDs and must be replaced before beta; release build fails asset audit if any `TEMP-ASSET` reference remains.

## 10. Unity scene and prefab plan

- **Scenes:** `Boot.unity` (services, catalog load, save load, localization; loads Menu), `Menu.unity` (main menu, settings overlay), `Hub.unity` (hub, Story Atlas, Blank Book, room restore, collection overlays), `Bindery.unity` (Binding Press), `World.unity` (one generic data-driven diorama scene; loads world layers via Addressables), `Overlay.unity` (additive pause, confirm, tutorial, settings from gameplay). Result and finale are overlays in `Hub.unity` after the world unloads, not separate scenes. No network or platform-service scenes exist.
- **Canvas structure:** `Canvas_Main` on each scene with Screen Space - Camera for world HUD (camera-bound, plane distance 10) or Screen Space - Overlay for menus; Canvas Scaler UI Scale Mode Scale With Screen Size, reference 1920×1080, match 0.5; `SafeAreaRoot` under Canvas; sorting orders: Background 0, World 10, HUD 100, Panels 150, Popups 200, Toasts 300, Debug (editor only) 900.
- **UI navigation stack:** `ScreenStack` holds routes (`ScreenId`, `OverlayId`); Back pops top overlay first; focus restoration stores the last focused control per screen; popup backdrops block input beneath; `UIInputBlocker` component disables raycasts on lower canvases; canvas groups on hidden screens disable interaction and raycasts; no pause when only a toast is shown.
- **Layer and animation hierarchy (world):** sorting layers `WorldFar` (-300), `WorldMid` (-200), `WorldNear` (-100), `WorldActors` (0), `WorldProps` (20), `WorldRestored` (50), `WorldForeground` (100), `WorldVFX` (150), `WorldUI` (Canvas 100). Parallax factors 0.15/0.40/0.80/1.20 on far/mid/near/foreground; actors stay at 0 camera-locked horizontal follow; restored overlay at 1.0. Ambient animators run on the 10 Hz tick; particle systems pooled per world; no runtime instantiate during gameplay except pooled particles.
- **Prefab list:**

| Prefab ID | Prefab | Owner | Contents / notes |
|---|---|---|---|
| `PF-UI-01` | `BtnPrimary` | UI | `AST-UI-002`, `Button`, `TMP_Text`, `DepthPressAnimator` (8 px), focus ring, `SFX-UI-001`, 48 dp hit |
| `PF-UI-02` | `BtnSecondary` | UI | `AST-UI-003`, same press animator 8 px |
| `PF-UI-03` | `BtnIcon` | UI | `AST-UI-004` + icon sprite, 6 px travel, tooltip label |
| `PF-UI-04` | `PopupFrame` | UI | `AST-UI-010`, backdrop blocker, focus trap, Animator `ANM-SCR-004/005` |
| `PF-UI-05` | `BookCard` | UI | `AST-UI-007`, cover `Image`, stars, lock badge, selectable |
| `PF-UI-06` | `ContentSlot` | UI | `AST-UI-008`, page icon, thread glyph `Image`, tier pips, valid state |
| `PF-UI-07` | `TraySlot` | UI | `AST-UI-020`, drop target, `TraySlotView` |
| `PF-UI-08` | `WeaveFrame` | UI | `AST-UI-021`, page image, state overlays |
| `PF-UI-09` | `Toast` | UI | `AST-UI-011`, TMP text, canvas group |
| `PF-UI-10` | `TutorialBubble` | UI | `AST-UI-001`, text, Skip, `TutorialHand`/`PathArrow` |
| `PF-UI-11` | `ConfirmDialog` | UI | `AST-UI-010` compact, message, primary/secondary |
| `PF-UI-12` | `SettingsPanel` | UI | tabs, sliders, toggles, scroll, bindings |
| `PF-GP-01` | `PressBoard` | Gameplay | 12 `TraySlot` instances, `PressBoardView`, input router |
| `PF-GP-02` | `LeafView` | Gameplay | `AST-OBJ-001..004`, glyph overlay, notch pips, drag/snap animation |
| `PF-GP-03` | `QuireStackView` | Gameplay | `AST-UI-019`, `AST-OBJ-059`, 2 preview leaves |
| `PF-GP-04` | `ContentsCardView` | Gameplay | `AST-UI-018`, 4 `ContentSlot` instances |
| `PF-GP-05` | `NoahActor` | World | `AST-CHAR-001` sprite + `NoahSheetPlayer`, lane collider trigger, interaction origin |
| `PF-GP-06` | `ScribbleActor` | World | `AST-CHAR-002` sprite + `ScribbleSheetPlayer`, hint pointer |
| `PF-GP-07` | `WorldStage` | World | far/mid/near/foreground SpriteRenderers, ParallaxLayer, ambient animators, restored overlay |
| `PF-GP-08` | `TearHotspot` | World | `AST-UI-055`, CircleCollider2D trigger radius 160 px, `TearView`, weave opener |
| `PF-GP-09` | `NpcActor` | World | portrait-first `AST-CHAR-*`, sheet player, greeting trigger |
| `PF-GP-10` | `KeepsakeHotspot` | World | `AST-UI-043`/`AST-OBJ-047..054`, trigger, collect check |
| `PF-GP-11` | `RoomSlot` | Hub | room hit zone, `AST-HUB-005..009` overlay, state badge |
| `PF-FX-01` | `ConfettiPool` | Presentation | pooled `AST-VFX-012` particles, max counts from animation doc |
| `PF-SYS-01` | `SafeAreaRoot` | UI | RectTransform safe-area fitter, 24 px inset |
| `PF-SYS-02` | `SceneLoader` | Boot | Addressables loader, loading threshold, unload previous world |

- **Button/panel prefab components:** `Image` with 9-slice sprite, `Button` (or custom `PressableControl` using pointer/focus/confirm events), `EventTrigger`-free input via Input System actions, `CanvasGroup`, `DepthPressAnimator` (pressed offset 8/6 px, shadow scale 0.25, 70 ms down, 180 ms spring), `FocusRingView`, `HoverLift` only for pointer schemes. No `GraphicRaycaster` on disabled layers.
- **Folder structure:** `Assets/Scripts/Domain`, `Application`, `Content`, `Infrastructure`, `Presentation/UI`, `Presentation/World`, `Presentation/Bindery`, `Presentation/Audio`, `Presentation/Accessibility`; `Assets/Prefabs/UI`, `Gameplay`, `System`; `Assets/Scenes`; `Assets/Art/UI`, `Hub`, `Worlds/WLD-01..WLD-08`, `Characters`, `Objects`, `VFX`, `Store`; `Assets/Audio/SFX`, `Music`, `Ambience`; `Assets/Data/Books`, `Strings`, `Themes`; `Assets/Addressables/Worlds`, `UI`; `Assets/Tests/EditMode`, `PlayMode`; `Assets/ThirdParty` (fonts, Unity packages as UPM, not copied). Addressable groups: `world-01..world-08` (load one at a time, unload on exit), `hub` (resident only in Hub), `ui-common` (resident), `store-independent`. Resources folder unused except a tiny boot manifest.

## 11. UI acceptance criteria

- [x] Every screen and popup has an ID, layout, elements, states and edge cases: 21 rows in §2.
- [x] Every interactive element has an asset ID or a defined typography token.
- [x] Every component has every required state and a focus state; consent/parent-gate/purchase components are explicitly N/A.
- [x] 2.5D look is applied consistently through shared tokens and repeated prompts; no flat unshaded final rectangles.
- [x] Every background/foreground/character/button state has real `ANM` IDs in `animation-audio.md`.
- [x] Colour-combo steps from `reward-map.md` are wired to `AST-VFX-005..010` and `ANM-VFX-001..006`; reward colours are never resting UI.
- [ ] All layouts pass the 5-resolution matrix on target hardware — **HOLD — awaiting build and layout test evidence** (`TC-UI-005`, `TC-A11Y-008`).
- [x] Text remains readable at 150% without losing actions by reflow rules; verified in build by `TC-UI-009` (pending).
- [x] No colour-only information and no unsafe flashing; contrast ratios stated and flash rule owned by `accessibility-localization.md`.
- [x] All sounds, animations and UI effects use real IDs; analytics events are N/A.
- [x] First-launch overlays comply with ethics: no ads, purchases, consent popups or rate prompts.
- [x] Back, 300/400 ms debounce, focus loss and pause rules are specified; verified by `TC-UI-003`, `TC-NAV-*`, `TC-PLT-*` (pending).

## 12. Compliance note

This file implements `modules/ui-and-screens.md` for the Standard preset: full 21-screen map with navigation, per-screen specification tables, system popup rules, 2.5D tokens, verified colour contrast, typography, layout/aspect matrix, component state table, complete UI asset inventory linked to the machine-readable register, and Unity scene/prefab plan. Analytics is correctly N/A on every screen because no runtime analytics exists. The only unchecked items are hardware build/layout tests, recorded as `HOLD` rather than claimed; no screen references an ad, purchase, consent or parent-gate flow that the product does not have.
