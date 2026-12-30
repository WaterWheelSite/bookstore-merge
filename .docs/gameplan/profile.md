# Game Profile — Bookstore Merge: The Library of Unwritten Worlds

Schema: `schemas/game-profile.schema.json`. Profile version: 1.0. Status: design baseline.

## Identity

- **Working title:** Bookstore Merge — The Library of Unwritten Worlds
- **One-line concept:** A cozy 2.5D story-puzzle adventure about mending unfinished books in your grandmother's magical bindery, then stepping through each completed book into its miniature world to weave the missing pages back into place.
- **Source material / reference:** Original game brief supplied by the user (`FACT-USER`, 2026-12-30). No existing game, book, film or franchise is copied.
- **Tagline:** "Some books tell stories. Some books create worlds. And one unfinished book is waiting for you to write its ending."
- **Profile version:** 1.0
- **Status:** design baseline complete; prototype untested (`HOLD — awaiting prototype test results`).

## Experience

- **Player fantasy:** You are Noah, a young Storykeeper who turns loose story fragments into real pages, opens doorways into living miniature worlds and saves forgotten characters from The Silence.
- **Player promise:** Every book you complete becomes a place you can enter; every page you bind visibly heals that place; every restored world makes your grandmother's bookshop feel more alive.
- **Core action:** Draw and merge matching loose leaves into Story Pages at the Binding Press, bind four pages to a book's Contents Card, then place those pages in the right gaps and order inside the book's 2.5D diorama.
- **Core rule:** Two leaves merge only when both their Story Thread and tier match; a book opens only when all four required pages are bound; a Story Weave heals only when each gap receives the right page in the authored order.
- **Core loop:** Choose a book → read its Contents Card → draw, merge, shelve and bind loose leaves → open the completed book → walk its diorama → solve three Story Weaves → restore the world → earn stars and Lamplight → return to the shop and unlock the next book or room.
- **Win condition:** Restore all eight books, complete the final Story Weave in *The Book of Noah*, and choose one of three prewritten last lines. The epilogue closes the story.
- **Fail condition:** No hard fail state exists. A Press Jam or an incorrect Story Weave is a local, reversible setback with a free rewind, reset or hint. No currency, star or story progress is lost.
- **Session length (target):** 12-18 minutes (`ASM-005`): one book (10-14 minutes) plus 2-4 minutes of shop, collection or room restoration.
- **Intended emotional / cognitive experience:** curiosity, gentle concentration, the "aha" of matching story logic, pride at a visibly healed world, warmth and closure.
- **Natural stopping point:** The Book Restored screen (stars, Lamplight count-up, Save confirmation, Next Book / Return to Shop) and any visit to the shop hub, which saves on entry.

## Classification (axes kept separate)

| Axis | Value |
|---|---|
| Primary experience / genre | Story-driven puzzle adventure |
| Secondary genre influences | Merge-crafting, cozy exploration, narrative restoration |
| Session model | Level session: one book-world is one 10-14 minute level; persistent bookshop hub |
| Content structure | 4 chapters × 2 books = 8 authored book-worlds; each book has 3 Story Weave gates and 4 crafted pages |
| Dimension | 2.5D: 2D layered side-view diorama with 3D-looking rendered sprites, pop-up depth and soft-depth presentation |
| Camera | Orthographic fixed side-view; gentle horizontal follow in worlds; framed zoom for Story Weave; no free camera |
| Art style and asset representation | Stylized hand-painted storybook miniature; 3D-looking rendered 2D sprites on layered 2D planes; painted UI with soft bevels and paper depth |
| Interaction model | Tap/click, drag-and-drop, select, point-to-walk, contextual interact, dialogue advance |
| Narrative model | Character-led linear story with authored vignettes and one prewritten final-line choice |
| Complexity | Layered: two interlocked deterministic rulesets (merge-craft and weave-order) plus a light collection hub; no systemic simulation |
| Platform and input | Mobile landscape first (Android 9+, iOS 15+) and Windows 10/11 desktop (Steam); touch, mouse/keyboard and gamepad (`ASM-003`) |
| Business model | Premium one-time purchase; no ads, IAP, subscription, live ops, notifications or runtime telemetry (`ASM-002`, `DEC-008`) |
| Production scale | Small-to-medium team; 8 distinct miniature worlds (`ASM-021`) |
| Preset | **Standard** (`ASM-001`; user requested the complete design and implementation plan in one go) |

## Audience and constraints

- **Intended audience / age band:** primary 8-12, secondary cozy adventure players 13+ and parents co-playing with younger children (`ASM-004`).
- **Age / safety considerations:** family-friendly fantasy peril only; no violence, gore, romance, horror, gambling, social pressure, external links, free-text input, accounts or purchases inside the game. The Silence is an absence, not a monster; the antagonist Mr. Quill is friendly and reasoned.
- **Accessibility needs:** WCAG 2.2 AA baseline; 4.5:1 normal text and 3:1 essential UI contrast; colourblind-safe thread glyphs and tier notches; reduced motion; full sound-off play; 150% text; keyboard/gamepad-only play; 48 dp touch targets; captions; independent audio and haptics toggles.
- **Team / skills:** small cross-functional team assumed: game designer/product owner, Unity programmer, 2D/UI artist, audio designer, QA, producer and legal/privacy reviewer (`ASM-021`).
- **Time / budget constraints:** 9-12 months and USD 180,000-260,000 assumed for planning only (`ASM-021`, verify with vendors).
- **Technical constraints:** offline-only; no server; no runtime generative AI; 2D renderer; four-layer diorama per world plus one hub; low-end Android memory budget 350 MB.
- **Reuse opportunities:** no Unity project or runtime code exists in the portfolio (`FACT-PROJECT`); only the Standard-preset documentation structure and Python validation approach in `perfect-block-fit` are reusable patterns. All runtime systems and assets are `NEW`; see `reuse-register.csv`.

## Player Needs Profile

| Item | Decision |
|---|---|
| Primary player types | Explorer, collector, story-lover; secondary relaxer and puzzle mastery seeker |
| Top three needs served | 1. Curiosity (what is inside this book?), 2. Competence (merge and story-logic insight), 3. Relatedness (Noah, Scribble, the rescued characters) |
| Additional needs served | Autonomy (which book/room to restore; final line choice), completion (Bookshelf and Keepsake collection), self-expression (final line, shop restoration order) |
| Needs intentionally not targeted | Competition, social comparison, time pressure, scarcity anxiety, power fantasy, grind |
| Why this player chooses this game | It offers short, gentle, meaningful puzzle sessions where the reward is a place coming back to life, not a score chase |
| Thank You Test sentence | "I'm glad I restored that story; the world felt warmer when its colour came back, and I want to see what is behind the next book." |

## Experience Hypothesis

"For story-loving puzzle players aged 8-14 and cozy adventure players, this game delivers the feeling of being a Storykeeper who crafts real pages and watches them bring miniature worlds back to life, through the two-stage merge-and-weave mechanic, and succeeds if at least 4 of 5 target players can explain how a merged page changes a world, want to restore the next book, and rate enjoyment at least 4/5 in the prototype test within one 15-minute session."

## Psych Rationale for the Core Experience

| Mechanic | Need served | Principle used | Evidence strength | How it is applied |
|---|---|---|---|---|
| Merge loose leaves (MECH-001) | Competence, completion | Goal gradient, clear cause and effect | Limited / Heuristic | Every fold visibly advances a specific Contents Card slot; the next page is always shown |
| Bind a page (MECH-002) | Ownership, competence | Endowed progress, IKEA-style ownership (Heuristic) | Heuristic | The player-made page is the key that opens the door and heals the world |
| Enter and restore the diorama (MECH-003) | Curiosity, relatedness, autonomy | Narrative transportation, peak-end | Heuristic | The world visibly changes after each gate; characters thank the player without guilt |
| Story Weave order (MECH-004) | Competence, autonomy | Aha moment, self-determination | Limited | Clues live in scene and dialogue; wrong answers give context, not punishment |
| Shop restoration (MECH-005) | Ownership, self-expression | Ownership, visible progress | Heuristic | Lamplight restores five visible rooms in any affordable order; no gameplay power is sold |
| Final-line choice (MECH-006) | Autonomy, self-expression | Self-determination, closure | Research / Limited | Three prewritten lines change the epilogue sentence and bookplate; no free text, no account |

## Risks and unknowns

- **The one thing that must be fun:** the moment a page the player merged is placed into its matching Story Gap and the diorama visibly heals, recolours and opens.
- **Largest design risk:** the Bindery may feel like a chore disconnected from the world. Mitigation: keep each press to 6-10 productive folds and 60-120 seconds, show the page's world artwork on every card, and enter the world immediately after binding.
- **Largest technical risk:** eight visually distinct four-layer 2.5D worlds may exceed the low-end mobile memory and art budget. Mitigation: one shared stage rig, one active world loaded through Addressables, four-layer atlases, shared shader/particle families and a one-world prototype spike.
- **Assumptions (`ASM`):** 22 entries in `registers/assumptions.md`.
- **Open questions (`OQ`):** 15 entries in `registers/open-questions.md`.

## Smallest prototype

- **Smallest prototype that tests the fun and the two risks:** one Unity greybox book (*The Tidewright's Map*) containing the 12-slot Press with the Book 1 recipe, a four-page Contents Card, one four-layer 2.5D diorama, three Story Weaves, one hinted Story Beat, one restored overlay and the Book Restored screen. The shop hub is a two-button stub (Start Book, View Shelf).
- **Success criteria:** Gate 4 pass test in `references/quality-gates-and-validation.md`: at least 4 of 5 understand the goal unaided, at least 4 of 5 want to play the next book, median enjoyment at least 4/5, median fairness at least 4/5, no crash or P0 blocker (`ASM-015`).
- **Test method:** five target players matching the Player Needs Profile (guardian consent and minor assent required; at least two low-skill or accessibility testers), 15-minute observed session, think-aloud, post-session 5-question form, notes stored without personal data. Record the outcome in `test-notes.md`; current outcome is `HOLD — awaiting prototype test results`.
