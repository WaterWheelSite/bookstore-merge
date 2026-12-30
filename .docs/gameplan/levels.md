# Level and Content Design

Owns the authored book-world structure, difficulty curve, content data format, the eight full sample books, content pipeline and validation. Rules live in `mechanics.md`; narrative beats live in `narrative.md`; rewards live in `reward-map.md`. The machine-readable source of truth is `data/books.json` (`storybook-schema/1`), validated and solved by `tools/verify_books.py`.

## 1. Structure

- **Chapters / worlds / content units:** 4 chapters × 2 book-worlds = **8 authored books**. One book is one level session (10-14 minutes target).
- **Acts per book:** 3 Story Weave gates (Acts 1, 2, 3), 4 crafted Story Pages, one optional Keepsake Note, one arrival beat, one midpoint beat and one restoration beat.
- **Launch totals:** 8 books, 4 chapters, 24 Story Weave gates, 32 Story Pages, 108 starting fragments, 8 Keepsake Notes, 28 story beats.
- **Difficulty tiers:** Tutorial 1 · Easy 1 · Medium 2 · Relax 1 · Hard 2 · Expert 1.
- **Content types:** tutorial 1 · standard 4 · relief 2 · finale 1. No daily puzzle, endless mode, timed challenge or live event exists.
- **Relief placement:** `BOOK-04` follows the first Medium book (`BOOK-03`); `BOOK-06` follows the first Hard book (`BOOK-05`). `BOOK-08` is the finale; no relief is placed after the finale because the game returns to the calm post-game Library.
- **New-element cadence:** a new thread, page tier or planning idea appears in every book, within the 5-10-level cadence rule because each book is longer than a micro-level and introduces at most one new idea.
- **No fail state:** every book is completable with hints and 1★; relief books use `Relax` tier and contain no new rule.

| Chapter | Title | Mystery question | Books | World IDs |
|---|---|---|---|---|
| `CH-01` | The First Door | Why do characters leave their books? | `LVL-01-01` The Tidewright's Map, `LVL-01-02` The Clockwork Sparrow | `WLD-01`, `WLD-02` |
| `CH-02` | The Unremembered | What is the shop becoming at night? | `LVL-02-01` The Kingdom That Forgot Dreaming, `LVL-02-02` The Orchard of Echoes | `WLD-03`, `WLD-04` |
| `CH-03` | The Borrowed Voices | Who is closing the stories? | `LVL-03-01` The City Under Glass, `LVL-03-02` The Night Market of Lost Names | `WLD-05`, `WLD-06` |
| `CH-04` | The Blank Page | Whose story is the blank book? | `LVL-04-01` The Margin, `LVL-04-02` The Book of Noah | `WLD-07`, `WLD-08` |

## 2. Difficulty curve

All targets are `ASM` starting values to validate in playtest. There is no timer and no move limit; the constraint is the 12-slot tray, the 6-10 par folds and optional decoy threads.

| Level range | Tier / type | New element | Target first-try success | Avg. time | Par folds / tray | Psych target | Notes |
|---|---|---|---|---|---|---|---|
| `LVL-01-01` | Tutorial / tutorial | Draw, merge, bind, walk, interact, weave (tutorial) | 90% | 12 min | 6 folds / 12 slots | Curiosity and safety: learn the loop without fear of error | No decoys; every starting leaf is used. Tutorial steps `TUT-001..TUT-012` run inside this book. |
| `LVL-01-02` | Easy / standard | First decoy thread (`CLOUD`) with no Contents Card slot | 88% | 14 min | 6 folds / 12 slots | Confidence: recognize a decoy thread and trust the Contents Card | Two `CLOUD` leaves are decoys; they may be merged or left in the tray without affecting completion. |
| `LVL-02-01` | Medium / standard | First tier-3 page (`DREAM`) and a 3-leaf decoy thread (`SHADOW`) | 78-80% | 15 min | 6 folds / 12 slots | Insight: plan a tier-3 page across several draws | 13 starting leaves force at least one merge or bind before the last draw; capacity 12 is tested. |
| `LVL-02-02` | Relax / relief | Relief press; two-page final weave and explicit first-then clue | 85% | 14 min | 6 folds / 12 slots | Warmth and relief: enjoy a gentler press and an emotional story beat | Relief after Book 3; two decoy `WIND` leaves and a shorter emotional press; clue order is explicit. |
| `LVL-03-01` | Hard / standard | Two tier-3 pages in one recipe; 15 fragments and 3 static decoys | 62-68% | 17 min | 8 folds / 12 slots | Mastery: spend folds only on required pages and manage tray space | Hard ramp: 15 starting leaves, 3 `STATIC` decoys, two tier-3 pages, par 8. |
| `LVL-03-02` | Medium / relief | Relief after Hard book; 12 fragments; nested `LANTERN` thread page | 78-80% | 15 min | 6 folds / 12 slots | Insight: plan a tier-3 page across several draws | Relief after Book 5; fewer decoys and no new frame, but the nested `LANTERN` page still needs planning. |
| `LVL-04-01` | Hard / standard | 16 fragments, 4 decoy leaves, tier-3 first gate and 8 par folds | 62-68% | 18 min | 8 folds / 12 slots | Mastery: spend folds only on required pages and manage tray space | Hard ramp: 16 starting leaves, 4 `INK` decoys, par 8; first gate requires a tier-3 `DOOR` page. |
| `LVL-04-02` | Expert / finale | Finale: 18 fragments, 4 decoy leaves, two tier-3 pages and 10 par folds | 58% | 20 min | 10 folds / 12 slots | Culmination: combine every mastered idea in the finale | Expert finale: 18 starting leaves, 4 `BLANK` decoys, par 10; ending choice `STB-027` follows the third gate. |

**Sawtooth check:** Book 1 Tutorial → Book 2 Easy → Book 3 Medium → Book 4 Relax (relief) → Book 5 Hard → Book 6 Medium/relief → Book 7 Hard → Book 8 Expert finale. Each ramp is followed by a lower-pressure book, and every book follows the setup → struggle → insight → payoff → afterglow → teaser arc owned by `references/game-feel-and-reward.md`.

## 3. Content unit specification and data format

Schema ID: `storybook-schema/1`; schema version: `1`; file: `data/books.json`. The same JSON is the authoring source, the Unity build input and the validator input.

| Field | Rule |
|---|---|
| `schema`, `version` | Must be exactly `storybook-schema/1` and `1`. |
| `tray_capacity`, `tier_max` | Global constants; exactly `12` and `3`. |
| `chapters[]` | Exactly 4, IDs `CH-01..CH-04`, two ordered books each, one mystery question each. |
| `books[].id` | `BOOK-01..BOOK-08`, unique, ordered. |
| `books[].level_id` | `LVL-<chapter>-<index>` mapping fixed in `EXPECTED_LEVELS`; one level per book. |
| `books[].chapter`, `world` | Existing `CH-*` and `WLD-01..WLD-08`; exactly one book per world. |
| `books[].tier`, `type` | `Tutorial`, `Easy`, `Medium`, `Relax`, `Hard`, `Expert`; `tutorial`, `standard`, `relief`, `finale`. |
| `par_folds` | Must equal the mathematical minimum `Σ(2^(tier-1) - 1)` over the four pages. |
| `threads[]` | 3-5 threads, each `key`, `name` and `glyph`; keys unique; every queue/page thread declared. |
| `pages[]` | Exactly 4; unique `PAGE-<book>-<A..D>`; unique `(thread, tier)` pairs; tier 2 or 3; belongs to exactly one gate. |
| `queue[]` | Ordered list of `[thread, 1]` leaves; must contain at least the required base leaves (`2^(tier-1)` per page) for each thread; extras are decoys; length 10-18. |
| `weave_gates[]` | Exactly 3, IDs `WEAVE-<book>-A/B/C`; acts 1-3; `x_fraction` 0.05-0.95; gate A/B take 1 page, gate C takes 2 pages in order; together use all 4 pages exactly once. |
| `weave_gates[].clue`, `restoration` | Non-empty, clue 8-100 characters; restoration describes the visible change; both localized by key. |
| `target_seconds`, `target_first_try` | Positive integers/percentage; `ASM` until playtest. |
| `world_mood`, `restored_effect` | One-sentence art and restoration brief; no gameplay rule. |

**Validated excerpt (Book 1 pages and queue):**

```json
{
  "id": "BOOK-01",
  "level_id": "LVL-01-01",
  "chapter": "CH-01",
  "world": "WLD-01",
  "tier": "Tutorial",
  "type": "tutorial",
  "par_folds": 6,
  "pages": [
    {
      "id": "PAGE-01-A",
      "thread": "TIDE",
      "tier": 2,
      "name": "The True Map",
      "gate": "WEAVE-01-A"
    },
    {
      "id": "PAGE-01-B",
      "thread": "CREW",
      "tier": 2,
      "name": "The Ready Crew",
      "gate": "WEAVE-01-B"
    },
    {
      "id": "PAGE-01-C",
      "thread": "WIND",
      "tier": 2,
      "name": "The Turning Wind",
      "gate": "WEAVE-01-C"
    },
    {
      "id": "PAGE-01-D",
      "thread": "TIDE",
      "tier": 3,
      "name": "The Sail at Dawn",
      "gate": "WEAVE-01-C"
    }
  ],
  "queue": [
    [
      "TIDE",
      1
    ],
    [
      "TIDE",
      1
    ],
    [
      "CREW",
      1
    ],
    [
      "TIDE",
      1
    ],
    [
      "WIND",
      1
    ],
    [
      "TIDE",
      1
    ],
    [
      "TIDE",
      1
    ],
    [
      "CREW",
      1
    ],
    [
      "TIDE",
      1
    ],
    [
      "WIND",
      1
    ]
  ]
}
```

**Required validation (`tools/verify_books.py`):** unique IDs; allowed enums; declared threads; page-to-gate mapping; queue supply sufficiency; exact par; 0-cost draw/bind and 1-cost merge Dijkstra solver proving a plan exists within 12 slots; exactly four binds; plan ends on a bind; star boundaries par-1/par/par+1/par+2/par+3; 8 books, 4 chapters, 32 pages, 24 gates, 28 beats.

## 4. Example content — all eight books in full

All eight launch books are specified in full below. Validator status: **PASS** — 8 books, 4 chapters, 32 pages, 24 gates, 108 starting fragments. Canonical plans are one valid minimum-fold solution found by the solver; hints are computed from the same rules rather than copied from these strings.

### 4.1 LVL-01-01 / BOOK-01 — The Tidewright's Map

| Field | Content |
|---|---|
| Book / level / world | `BOOK-01` / `LVL-01-01` / `WLD-01` |
| Chapter | `CH-01` — The First Door |
| Tier / type | Tutorial / tutorial |
| Goal | Bind four Story Pages on the Contents Card, enter `WLD-01`, solve 3 Story Weaves, restore the Heart Page and reach Book Restored. |
| World mood | A fogbound pirate cove where the wind has forgotten how to blow. |
| Restored effect | Fog lifts, the sails fill, and the lighthouse beam turns gold across the bay. |
| Layout / capacity | 12-slot tray; ordered Quire Stack of 10 leaves; 0 decoy leaf/leaves. |
| Threads | `TIDE` Tide (glyph: wave); `CREW` Crew (glyph: knot); `WIND` Wind (glyph: swirl) |
| Par / star thresholds | Par **6** folds → 3★ at ≤6; 2★ at 7-8; 1★ at ≥9 folds. No timer, no move limit, no fail. |
| Expected time / first-try target | 720 s (12 min); 90% first-try with hints available (`ASM`). |
| Teaching purpose | Draw, merge, bind, walk, interact, weave (tutorial) |
| Story beats | STB-002, STB-003, STB-004 |
| Music | `MUS-003` base theme; `MUS-011` Heart Stem. |

**Contents Card (required pages)**

| Page ID | Thread | Tier | Page name | Gate |
|---|---|---|---|---|
| `PAGE-01-A` | `TIDE` | 2 | The True Map | `WEAVE-01-A` |
| `PAGE-01-B` | `CREW` | 2 | The Ready Crew | `WEAVE-01-B` |
| `PAGE-01-C` | `WIND` | 2 | The Turning Wind | `WEAVE-01-C` |
| `PAGE-01-D` | `TIDE` | 3 | The Sail at Dawn | `WEAVE-01-C` |

**Story Weave gates**

| Gate ID | Act / x | Solution (ordered) | Clue | Restoration |
|---|---|---|---|---|
| `WEAVE-01-A` | 1 / 0.24 | `PAGE-01-A` | The chart is blank until someone draws the true north. | A chalk map inks itself across the captain's table; the first rope bridge appears. |
| `WEAVE-01-B` | 2 / 0.52 | `PAGE-01-B` | A ship needs hands that answer when called. | Lanterns wake along the deck; the silent crew regain their voices. |
| `WEAVE-01-C` | 3 / 0.82 | `PAGE-01-C` → `PAGE-01-D` | First the wind turns. Then the sail can carry the dawn. | The sails billow, the fog parts and Captain Wren's ship glides into sunrise. |

**Starting queue**

`TIDE`-1 → `TIDE`-1 → `CREW`-1 → `TIDE`-1 → `WIND`-1 → `TIDE`-1 → `TIDE`-1 → `CREW`-1 → `TIDE`-1 → `WIND`-1

**Intended solution (solver-verified):** 6 folds, 10 draws, 6 merges, 4 binds, maximum tray occupancy 10/12. One canonical plan: draw TIDE t1 → draw TIDE t1 → draw CREW t1 → draw TIDE t1 → draw WIND t1 → draw TIDE t1 → draw TIDE t1 → draw CREW t1 → draw TIDE t1 → draw WIND t1 → merge two TIDE t1 → t2 → bind PAGE-01-A → merge two CREW t1 → t2 → bind PAGE-01-B → merge two WIND t1 → t2 → bind PAGE-01-C → merge two TIDE t1 → t2 → merge two TIDE t1 → t2 → merge two TIDE t2 → t3 → bind PAGE-01-D.

**Psych rationale:** Curiosity and safety: learn the loop without fear of error (need: competence/curiosity; principle: goal gradient and clear cause-and-effect; evidence strength: Limited / Heuristic). Star mastery is optional and never gates the next book.

**Data-format conformance:** `id=BOOK-01`, `level_id=LVL-01-01`, `chapter=CH-01`, `world=WLD-01`, `tier=Tutorial`, `type=tutorial`, `par=6`, 4 pages, 3 gates, 10 queue items; validated by `tools/verify_books.py`.

### 4.2 LVL-01-02 / BOOK-02 — The Clockwork Sparrow

| Field | Content |
|---|---|
| Book / level / world | `BOOK-02` / `LVL-01-02` / `WLD-02` |
| Chapter | `CH-01` — The First Door |
| Tier / type | Easy / standard |
| Goal | Bind four Story Pages on the Contents Card, enter `WLD-02`, solve 3 Story Weaves, restore the Heart Page and reach Book Restored. |
| World mood | A rain-slicked clocktower city where every clock has stopped at half past midnight. |
| Restored effect | Rain turns to gold mist, the tower hands turn, and the sparrow sings the hour. |
| Layout / capacity | 12-slot tray; ordered Quire Stack of 12 leaves; 2 decoy leaf/leaves. |
| Threads | `GEAR` Gear (glyph: cog); `NOTE` Note (glyph: quaver); `BELL` Bell (glyph: bell); `CLOUD` Cloud (glyph: cloud) |
| Par / star thresholds | Par **6** folds → 3★ at ≤6; 2★ at 7-8; 1★ at ≥9 folds. No timer, no move limit, no fail. |
| Expected time / first-try target | 840 s (14 min); 88% first-try with hints available (`ASM`). |
| Teaching purpose | First decoy thread (`CLOUD`) with no Contents Card slot |
| Story beats | STB-005, STB-006, STB-007 |
| Music | `MUS-004` base theme; `MUS-012` Heart Stem. |

**Contents Card (required pages)**

| Page ID | Thread | Tier | Page name | Gate |
|---|---|---|---|---|
| `PAGE-02-A` | `GEAR` | 2 | The Winding Key | `WEAVE-02-A` |
| `PAGE-02-B` | `NOTE` | 2 | The Sparrow's Note | `WEAVE-02-B` |
| `PAGE-02-C` | `BELL` | 2 | The Midnight Chime | `WEAVE-02-C` |
| `PAGE-02-D` | `GEAR` | 3 | The Turning Hour | `WEAVE-02-C` |

**Story Weave gates**

| Gate ID | Act / x | Solution (ordered) | Clue | Restoration |
|---|---|---|---|---|
| `WEAVE-02-A` | 1 / 0.24 | `PAGE-02-A` | The tower has a keyhole shaped like a small gear. | Rooftop lanterns flicker on and the first staircase unfolds. |
| `WEAVE-02-B` | 2 / 0.52 | `PAGE-02-B` | Tock taps a rhythm, waiting for the note that answers. | The clockwork sparrow lifts its head; a single bright note hangs in the rain. |
| `WEAVE-02-C` | 3 / 0.82 | `PAGE-02-C` → `PAGE-02-D` | The chime calls the hour; the hour turns the whole tower. | The bell rings, gears turn across the city and the dawn arrives at last. |

**Starting queue**

`GEAR`-1 → `GEAR`-1 → `NOTE`-1 → `GEAR`-1 → `BELL`-1 → `GEAR`-1 → `GEAR`-1 → `CLOUD`-1 → `NOTE`-1 → `GEAR`-1 → `BELL`-1 → `CLOUD`-1

**Intended solution (solver-verified):** 6 folds, 11 draws, 6 merges, 4 binds, maximum tray occupancy 11/12. One canonical plan: draw GEAR t1 → draw GEAR t1 → draw NOTE t1 → draw GEAR t1 → draw BELL t1 → draw GEAR t1 → draw GEAR t1 → draw CLOUD t1 → draw NOTE t1 → draw GEAR t1 → draw BELL t1 → merge two GEAR t1 → t2 → bind PAGE-02-A → merge two NOTE t1 → t2 → bind PAGE-02-B → merge two BELL t1 → t2 → bind PAGE-02-C → merge two GEAR t1 → t2 → merge two GEAR t1 → t2 → merge two GEAR t2 → t3 → bind PAGE-02-D.

**Psych rationale:** Confidence: recognize a decoy thread and trust the Contents Card (need: competence/curiosity; principle: goal gradient and clear cause-and-effect; evidence strength: Limited / Heuristic). Star mastery is optional and never gates the next book.

**Data-format conformance:** `id=BOOK-02`, `level_id=LVL-01-02`, `chapter=CH-01`, `world=WLD-02`, `tier=Easy`, `type=standard`, `par=6`, 4 pages, 3 gates, 12 queue items; validated by `tools/verify_books.py`.

### 4.3 LVL-02-01 / BOOK-03 — The Kingdom That Forgot Dreaming

| Field | Content |
|---|---|
| Book / level / world | `BOOK-03` / `LVL-02-01` / `WLD-03` |
| Chapter | `CH-02` — The Unremembered |
| Tier / type | Medium / standard |
| Goal | Bind four Story Pages on the Contents Card, enter `WLD-03`, solve 3 Story Weaves, restore the Heart Page and reach Book Restored. |
| World mood | A storybook kingdom at dusk where every lantern has gone dark and nobody remembers their dreams. |
| Restored effect | Paper stars unfold, castle windows glow and tiny dream-creatures drift over the sleeping town. |
| Layout / capacity | 12-slot tray; ordered Quire Stack of 13 leaves; 3 decoy leaf/leaves. |
| Threads | `LANTERN` Lantern (glyph: lantern); `CROWN` Crown (glyph: crown); `DREAM` Dream (glyph: star); `DAWN` Dawn (glyph: sun); `SHADOW` Shadow (glyph: crescent) |
| Par / star thresholds | Par **6** folds → 3★ at ≤6; 2★ at 7-8; 1★ at ≥9 folds. No timer, no move limit, no fail. |
| Expected time / first-try target | 900 s (15 min); 78% first-try with hints available (`ASM`). |
| Teaching purpose | First tier-3 page (`DREAM`) and a 3-leaf decoy thread (`SHADOW`) |
| Story beats | STB-008, STB-009, STB-010 |
| Music | `MUS-005` base theme; `MUS-013` Heart Stem. |

**Contents Card (required pages)**

| Page ID | Thread | Tier | Page name | Gate |
|---|---|---|---|---|
| `PAGE-03-A` | `LANTERN` | 2 | The Sleeping Lantern | `WEAVE-03-A` |
| `PAGE-03-B` | `CROWN` | 2 | The Dreamer's Crown | `WEAVE-03-B` |
| `PAGE-03-C` | `DREAM` | 3 | The First Dream | `WEAVE-03-C` |
| `PAGE-03-D` | `DAWN` | 2 | The Morning Bell | `WEAVE-03-C` |

**Story Weave gates**

| Gate ID | Act / x | Solution (ordered) | Clue | Restoration |
|---|---|---|---|---|
| `WEAVE-03-A` | 1 / 0.24 | `PAGE-03-A` | Lumi holds an unlit lantern and looks toward the dark castle road. | The lantern catches a small moon; the road to the castle appears. |
| `WEAVE-03-B` | 2 / 0.52 | `PAGE-03-B` | The empty throne waits for the one who dares to dream first. | The crown settles on the sleeping shepherd's head; castle windows warm. |
| `WEAVE-03-C` | 3 / 0.82 | `PAGE-03-C` → `PAGE-03-D` | A dream comes first; morning answers it with a bell. | Paper stars rise, a dream unfurls across the sky and the morning bell rings. |

**Starting queue**

`LANTERN`-1 → `LANTERN`-1 → `CROWN`-1 → `DREAM`-1 → `DREAM`-1 → `DAWN`-1 → `SHADOW`-1 → `DREAM`-1 → `DREAM`-1 → `CROWN`-1 → `DAWN`-1 → `SHADOW`-1 → `SHADOW`-1

**Intended solution (solver-verified):** 6 folds, 11 draws, 6 merges, 4 binds, maximum tray occupancy 11/12. One canonical plan: draw LANTERN t1 → draw LANTERN t1 → draw CROWN t1 → draw DREAM t1 → draw DREAM t1 → draw DAWN t1 → draw SHADOW t1 → draw DREAM t1 → draw DREAM t1 → draw CROWN t1 → draw DAWN t1 → merge two LANTERN t1 → t2 → bind PAGE-03-A → merge two CROWN t1 → t2 → bind PAGE-03-B → merge two DAWN t1 → t2 → bind PAGE-03-D → merge two DREAM t1 → t2 → merge two DREAM t1 → t2 → merge two DREAM t2 → t3 → bind PAGE-03-C.

**Psych rationale:** Insight: plan a tier-3 page across several draws (need: competence/curiosity; principle: goal gradient and clear cause-and-effect; evidence strength: Limited / Heuristic). Star mastery is optional and never gates the next book.

**Data-format conformance:** `id=BOOK-03`, `level_id=LVL-02-01`, `chapter=CH-02`, `world=WLD-03`, `tier=Medium`, `type=standard`, `par=6`, 4 pages, 3 gates, 13 queue items; validated by `tools/verify_books.py`.

### 4.4 LVL-02-02 / BOOK-04 — The Orchard of Echoes

| Field | Content |
|---|---|
| Book / level / world | `BOOK-04` / `LVL-02-02` / `WLD-04` |
| Chapter | `CH-02` — The Unremembered |
| Tier / type | Relax / relief |
| Goal | Bind four Story Pages on the Contents Card, enter `WLD-04`, solve 3 Story Weaves, restore the Heart Page and reach Book Restored. |
| World mood | An autumn orchard where half-heard voices hang in the branches like lanterns. |
| Restored effect | Warm leaves drift upward, echoes gather into a lullaby and the trees bloom with paper blossoms. |
| Layout / capacity | 12-slot tray; ordered Quire Stack of 12 leaves; 2 decoy leaf/leaves. |
| Threads | `SEED` Seed (glyph: seed); `ECHO` Echo (glyph: ripple); `SONG` Song (glyph: quaver); `WIND` Wind (glyph: swirl) |
| Par / star thresholds | Par **6** folds → 3★ at ≤6; 2★ at 7-8; 1★ at ≥9 folds. No timer, no move limit, no fail. |
| Expected time / first-try target | 840 s (14 min); 85% first-try with hints available (`ASM`). |
| Teaching purpose | Relief press; two-page final weave and explicit first-then clue |
| Story beats | STB-011, STB-012, STB-013 |
| Music | `MUS-006` base theme; `MUS-014` Heart Stem. |

**Contents Card (required pages)**

| Page ID | Thread | Tier | Page name | Gate |
|---|---|---|---|---|
| `PAGE-04-A` | `SEED` | 2 | The First Seed | `WEAVE-04-A` |
| `PAGE-04-B` | `ECHO` | 2 | The Echoing Grove | `WEAVE-04-B` |
| `PAGE-04-C` | `SONG` | 2 | The Lullaby | `WEAVE-04-C` |
| `PAGE-04-D` | `SEED` | 3 | The New Orchard | `WEAVE-04-C` |

**Story Weave gates**

| Gate ID | Act / x | Solution (ordered) | Clue | Restoration |
|---|---|---|---|---|
| `WEAVE-04-A` | 1 / 0.24 | `PAGE-04-A` | Orin presses an empty patch of soil where the first tree must stand. | A paper sapling unfolds; a path of roots carries Noah forward. |
| `WEAVE-04-B` | 2 / 0.52 | `PAGE-04-B` | The trees are waiting for an echo to answer their own. | Hanging echoes ring like bells and the orchard colours deepen. |
| `WEAVE-04-C` | 3 / 0.82 | `PAGE-04-C` → `PAGE-04-D` | Sing the lullaby first; then the whole orchard can grow. | The lullaby gathers every echo; a new orchard blooms across the hillside. |

**Starting queue**

`SEED`-1 → `SEED`-1 → `ECHO`-1 → `SEED`-1 → `SONG`-1 → `SEED`-1 → `ECHO`-1 → `SEED`-1 → `WIND`-1 → `SEED`-1 → `SONG`-1 → `WIND`-1

**Intended solution (solver-verified):** 6 folds, 11 draws, 6 merges, 4 binds, maximum tray occupancy 11/12. One canonical plan: draw SEED t1 → draw SEED t1 → draw ECHO t1 → draw SEED t1 → draw SONG t1 → draw SEED t1 → draw ECHO t1 → draw SEED t1 → draw WIND t1 → draw SEED t1 → draw SONG t1 → merge two SEED t1 → t2 → bind PAGE-04-A → merge two ECHO t1 → t2 → bind PAGE-04-B → merge two SONG t1 → t2 → bind PAGE-04-C → merge two SEED t1 → t2 → merge two SEED t1 → t2 → merge two SEED t2 → t3 → bind PAGE-04-D.

**Psych rationale:** Warmth and relief: enjoy a gentler press and an emotional story beat (need: competence/curiosity; principle: goal gradient and clear cause-and-effect; evidence strength: Limited / Heuristic). Star mastery is optional and never gates the next book.

**Data-format conformance:** `id=BOOK-04`, `level_id=LVL-02-02`, `chapter=CH-02`, `world=WLD-04`, `tier=Relax`, `type=relief`, `par=6`, 4 pages, 3 gates, 12 queue items; validated by `tools/verify_books.py`.

### 4.5 LVL-03-01 / BOOK-05 — The City Under Glass

| Field | Content |
|---|---|
| Book / level / world | `BOOK-05` / `LVL-03-01` / `WLD-05` |
| Chapter | `CH-03` — The Borrowed Voices |
| Tier / type | Hard / standard |
| Goal | Bind four Story Pages on the Contents Card, enter `WLD-05`, solve 3 Story Weaves, restore the Heart Page and reach Book Restored. |
| World mood | A futuristic city frozen inside a glass snow-globe, its people paused mid-step. |
| Restored effect | Frost melts from the domes, mag-rail lights wake and the frozen crowd begins to move. |
| Layout / capacity | 12-slot tray; ordered Quire Stack of 15 leaves; 3 decoy leaf/leaves. |
| Threads | `SIGNAL` Signal (glyph: signal); `GLASS` Glass (glyph: diamond); `SNOW` Snow (glyph: snowflake); `STATIC` Static (glyph: zigzag) |
| Par / star thresholds | Par **8** folds → 3★ at ≤8; 2★ at 9-10; 1★ at ≥11 folds. No timer, no move limit, no fail. |
| Expected time / first-try target | 1020 s (17 min); 68% first-try with hints available (`ASM`). |
| Teaching purpose | Two tier-3 pages in one recipe; 15 fragments and 3 static decoys |
| Story beats | STB-015, STB-016, STB-017 |
| Music | `MUS-007` base theme; `MUS-015` Heart Stem. |

**Contents Card (required pages)**

| Page ID | Thread | Tier | Page name | Gate |
|---|---|---|---|---|
| `PAGE-05-A` | `SIGNAL` | 3 | The Signal | `WEAVE-05-A` |
| `PAGE-05-B` | `GLASS` | 2 | The Glass Key | `WEAVE-05-B` |
| `PAGE-05-C` | `SNOW` | 2 | The Thaw | `WEAVE-05-C` |
| `PAGE-05-D` | `GLASS` | 3 | The Promise | `WEAVE-05-C` |

**Story Weave gates**

| Gate ID | Act / x | Solution (ordered) | Clue | Restoration |
|---|---|---|---|---|
| `WEAVE-05-A` | 1 / 0.24 | `PAGE-05-A` | Vale points to a silent tower with one dark antenna. | The antenna blinks awake; a frozen walkway hums into motion. |
| `WEAVE-05-B` | 2 / 0.52 | `PAGE-05-B` | A glass lock waits for a key cut from glass, not steel. | The dome door opens and warm light spills over the frozen street. |
| `WEAVE-05-C` | 3 / 0.82 | `PAGE-05-C` → `PAGE-05-D` | Thaw the frost first; then the kept promise can move the city. | Frost runs off the glass, the city exhales and a thousand tiny lights move at once. |

**Starting queue**

`SIGNAL`-1 → `SIGNAL`-1 → `GLASS`-1 → `GLASS`-1 → `SIGNAL`-1 → `SIGNAL`-1 → `SNOW`-1 → `STATIC`-1 → `GLASS`-1 → `GLASS`-1 → `SNOW`-1 → `STATIC`-1 → `GLASS`-1 → `GLASS`-1 → `STATIC`-1

**Intended solution (solver-verified):** 8 folds, 14 draws, 8 merges, 4 binds, maximum tray occupancy 12/12. One canonical plan: draw SIGNAL t1 → draw SIGNAL t1 → draw GLASS t1 → draw GLASS t1 → draw SIGNAL t1 → draw SIGNAL t1 → draw SNOW t1 → draw STATIC t1 → draw GLASS t1 → draw GLASS t1 → draw SNOW t1 → draw STATIC t1 → merge two GLASS t1 → t2 → draw GLASS t1 → bind PAGE-05-B → draw GLASS t1 → merge two SNOW t1 → t2 → bind PAGE-05-C → merge two SIGNAL t1 → t2 → merge two SIGNAL t1 → t2 → merge two SIGNAL t2 → t3 → bind PAGE-05-A → merge two GLASS t1 → t2 → merge two GLASS t1 → t2 → merge two GLASS t2 → t3 → bind PAGE-05-D.

**Psych rationale:** Mastery: spend folds only on required pages and manage tray space (need: competence/curiosity; principle: goal gradient and clear cause-and-effect; evidence strength: Limited / Heuristic). Star mastery is optional and never gates the next book.

**Data-format conformance:** `id=BOOK-05`, `level_id=LVL-03-01`, `chapter=CH-03`, `world=WLD-05`, `tier=Hard`, `type=standard`, `par=8`, 4 pages, 3 gates, 15 queue items; validated by `tools/verify_books.py`.

### 4.6 LVL-03-02 / BOOK-06 — The Night Market of Lost Names

| Field | Content |
|---|---|
| Book / level / world | `BOOK-06` / `LVL-03-02` / `WLD-06` |
| Chapter | `CH-03` — The Borrowed Voices |
| Tier / type | Medium / relief |
| Goal | Bind four Story Pages on the Contents Card, enter `WLD-06`, solve 3 Story Weaves, restore the Heart Page and reach Book Restored. |
| World mood | A lantern-lit bazaar where every stall trades in names and no one can read their own tag. |
| Restored effect | Paper lanterns bloom, name tags glow in gold and the night market remembers who it belongs to. |
| Layout / capacity | 12-slot tray; ordered Quire Stack of 12 leaves; 2 decoy leaf/leaves. |
| Threads | `LANTERN` Lantern (glyph: lantern); `NAME` Name (glyph: tag); `BARGAIN` Bargain (glyph: scales); `MASK` Mask (glyph: mask) |
| Par / star thresholds | Par **6** folds → 3★ at ≤6; 2★ at 7-8; 1★ at ≥9 folds. No timer, no move limit, no fail. |
| Expected time / first-try target | 900 s (15 min); 80% first-try with hints available (`ASM`). |
| Teaching purpose | Relief after Hard book; 12 fragments; nested `LANTERN` thread page |
| Story beats | STB-018, STB-019, STB-020 |
| Music | `MUS-008` base theme; `MUS-016` Heart Stem. |

**Contents Card (required pages)**

| Page ID | Thread | Tier | Page name | Gate |
|---|---|---|---|---|
| `PAGE-06-A` | `LANTERN` | 2 | The Lantern | `WEAVE-06-A` |
| `PAGE-06-B` | `NAME` | 2 | The True Name | `WEAVE-06-B` |
| `PAGE-06-C` | `BARGAIN` | 2 | The Kind Bargain | `WEAVE-06-C` |
| `PAGE-06-D` | `LANTERN` | 3 | The Way Home | `WEAVE-06-C` |

**Story Weave gates**

| Gate ID | Act / x | Solution (ordered) | Clue | Restoration |
|---|---|---|---|---|
| `WEAVE-06-A` | 1 / 0.24 | `PAGE-06-A` | Nima's stall is dark; one unlit lantern hangs above it. | The stall lantern glows and a ribbon of lanterns lights the market lane. |
| `WEAVE-06-B` | 2 / 0.52 | `PAGE-06-B` | The blank name tag belongs to the mender who gave hers away. | Nima's tag fills with gold ink; nearby stalls remember their keepers. |
| `WEAVE-06-C` | 3 / 0.82 | `PAGE-06-C` → `PAGE-06-D` | Make a kind bargain first; then the lanterns can lead everyone home. | Every lantern blooms into gold and the night market becomes a path home. |

**Starting queue**

`LANTERN`-1 → `LANTERN`-1 → `NAME`-1 → `LANTERN`-1 → `BARGAIN`-1 → `MASK`-1 → `LANTERN`-1 → `LANTERN`-1 → `NAME`-1 → `BARGAIN`-1 → `MASK`-1 → `LANTERN`-1

**Intended solution (solver-verified):** 6 folds, 12 draws, 6 merges, 4 binds, maximum tray occupancy 12/12. One canonical plan: draw LANTERN t1 → draw LANTERN t1 → draw NAME t1 → draw LANTERN t1 → draw BARGAIN t1 → draw MASK t1 → draw LANTERN t1 → draw LANTERN t1 → draw NAME t1 → draw BARGAIN t1 → draw MASK t1 → draw LANTERN t1 → merge two LANTERN t1 → t2 → bind PAGE-06-A → merge two NAME t1 → t2 → bind PAGE-06-B → merge two BARGAIN t1 → t2 → bind PAGE-06-C → merge two LANTERN t1 → t2 → merge two LANTERN t1 → t2 → merge two LANTERN t2 → t3 → bind PAGE-06-D.

**Psych rationale:** Insight: plan a tier-3 page across several draws (need: competence/curiosity; principle: goal gradient and clear cause-and-effect; evidence strength: Limited / Heuristic). Star mastery is optional and never gates the next book.

**Data-format conformance:** `id=BOOK-06`, `level_id=LVL-03-02`, `chapter=CH-03`, `world=WLD-06`, `tier=Medium`, `type=relief`, `par=6`, 4 pages, 3 gates, 12 queue items; validated by `tools/verify_books.py`.

### 4.7 LVL-04-01 / BOOK-07 — The Margin

| Field | Content |
|---|---|
| Book / level / world | `BOOK-07` / `LVL-04-01` / `WLD-07` |
| Chapter | `CH-04` — The Blank Page |
| Tier / type | Hard / standard |
| Goal | Bind four Story Pages on the Contents Card, enter `WLD-07`, solve 3 Story Weaves, restore the Heart Page and reach Book Restored. |
| World mood | A patchwork refuge at the edge of the page where rescued characters build a home from margin notes. |
| Restored effect | Patchwork rooms assemble into a warm shelter, doors to every rescued world open and the Stray becomes its keeper. |
| Layout / capacity | 12-slot tray; ordered Quire Stack of 16 leaves; 4 decoy leaf/leaves. |
| Threads | `DOOR` Door (glyph: door); `KEEPER` Keeper (glyph: key); `REFUGE` Refuge (glyph: hearth); `INK` Ink (glyph: drop) |
| Par / star thresholds | Par **8** folds → 3★ at ≤8; 2★ at 9-10; 1★ at ≥11 folds. No timer, no move limit, no fail. |
| Expected time / first-try target | 1080 s (18 min); 62% first-try with hints available (`ASM`). |
| Teaching purpose | 16 fragments, 4 decoy leaves, tier-3 first gate and 8 par folds |
| Story beats | STB-021, STB-022, STB-023 |
| Music | `MUS-009` base theme; `MUS-017` Heart Stem. |

**Contents Card (required pages)**

| Page ID | Thread | Tier | Page name | Gate |
|---|---|---|---|---|
| `PAGE-07-A` | `DOOR` | 3 | The Door | `WEAVE-07-A` |
| `PAGE-07-B` | `KEEPER` | 2 | The Keeper's Key | `WEAVE-07-B` |
| `PAGE-07-C` | `REFUGE` | 2 | The Hearth | `WEAVE-07-C` |
| `PAGE-07-D` | `REFUGE` | 3 | The Refuge | `WEAVE-07-C` |

**Story Weave gates**

| Gate ID | Act / x | Solution (ordered) | Clue | Restoration |
|---|---|---|---|---|
| `WEAVE-07-A` | 1 / 0.24 | `PAGE-07-A` | The Stray waits beside a doorframe drawn in six different inks. | The patchwork door swings open onto a corridor of rescued worlds. |
| `WEAVE-07-B` | 2 / 0.52 | `PAGE-07-B` | A refuge needs someone willing to keep its key. | A small key settles into the Stray's palm; lamps light along the corridor. |
| `WEAVE-07-C` | 3 / 0.82 | `PAGE-07-C` → `PAGE-07-D` | Light the hearth first; only then does the whole refuge feel like home. | The hearth catches, patchwork rooms fold into a home and every rescued door glows. |

**Starting queue**

`DOOR`-1 → `DOOR`-1 → `REFUGE`-1 → `KEEPER`-1 → `DOOR`-1 → `INK`-1 → `REFUGE`-1 → `REFUGE`-1 → `REFUGE`-1 → `INK`-1 → `KEEPER`-1 → `DOOR`-1 → `INK`-1 → `REFUGE`-1 → `REFUGE`-1 → `INK`-1

**Intended solution (solver-verified):** 8 folds, 15 draws, 8 merges, 4 binds, maximum tray occupancy 12/12. One canonical plan: draw DOOR t1 → draw DOOR t1 → draw REFUGE t1 → draw KEEPER t1 → draw DOOR t1 → draw INK t1 → draw REFUGE t1 → draw REFUGE t1 → draw REFUGE t1 → draw INK t1 → draw KEEPER t1 → draw DOOR t1 → merge two KEEPER t1 → t2 → draw INK t1 → bind PAGE-07-B → draw REFUGE t1 → merge two REFUGE t1 → t2 → draw REFUGE t1 → bind PAGE-07-C → merge two DOOR t1 → t2 → merge two DOOR t1 → t2 → merge two DOOR t2 → t3 → bind PAGE-07-A → merge two REFUGE t1 → t2 → merge two REFUGE t1 → t2 → merge two REFUGE t2 → t3 → bind PAGE-07-D.

**Psych rationale:** Mastery: spend folds only on required pages and manage tray space (need: competence/curiosity; principle: goal gradient and clear cause-and-effect; evidence strength: Limited / Heuristic). Star mastery is optional and never gates the next book.

**Data-format conformance:** `id=BOOK-07`, `level_id=LVL-04-01`, `chapter=CH-04`, `world=WLD-07`, `tier=Hard`, `type=standard`, `par=8`, 4 pages, 3 gates, 16 queue items; validated by `tools/verify_books.py`.

### 4.8 LVL-04-02 / BOOK-08 — The Book of Noah

| Field | Content |
|---|---|
| Book / level / world | `BOOK-08` / `LVL-04-02` / `WLD-08` |
| Chapter | `CH-04` — The Blank Page |
| Tier / type | Expert / finale |
| Goal | Bind four Story Pages on the Contents Card, enter `WLD-08`, solve 3 Story Weaves, restore the Heart Page and reach Book Restored. |
| World mood | Inside the blank book: a dawn-lit expanse of fresh pages where Noah's own story is waiting to begin. |
| Restored effect | Noah's handwriting fills the sky, the blank book becomes a living doorway and the shop opens into the Library of Unwritten Worlds. |
| Layout / capacity | 12-slot tray; ordered Quire Stack of 18 leaves; 4 decoy leaf/leaves. |
| Threads | `FIRST` First (glyph: pen); `CHOICE` Choice (glyph: fork); `NEXT` Next (glyph: arrow); `BLANK` Blank (glyph: square) |
| Par / star thresholds | Par **10** folds → 3★ at ≤10; 2★ at 11-12; 1★ at ≥13 folds. No timer, no move limit, no fail. |
| Expected time / first-try target | 1200 s (20 min); 58% first-try with hints available (`ASM`). |
| Teaching purpose | Finale: 18 fragments, 4 decoy leaves, two tier-3 pages and 10 par folds |
| Story beats | STB-024, STB-025, STB-026, STB-027 |
| Music | `MUS-010` base theme; `MUS-018` Heart Stem. |

**Contents Card (required pages)**

| Page ID | Thread | Tier | Page name | Gate |
|---|---|---|---|---|
| `PAGE-08-A` | `FIRST` | 3 | The First Line | `WEAVE-08-A` |
| `PAGE-08-B` | `CHOICE` | 3 | The Choice | `WEAVE-08-B` |
| `PAGE-08-C` | `NEXT` | 2 | The Next Page | `WEAVE-08-C` |
| `PAGE-08-D` | `NEXT` | 3 | The Ending That Begins | `WEAVE-08-C` |

**Story Weave gates**

| Gate ID | Act / x | Solution (ordered) | Clue | Restoration |
|---|---|---|---|---|
| `WEAVE-08-A` | 1 / 0.24 | `PAGE-08-A` | Every story begins with one honest line, not a perfect one. | A single line of ink crosses the sky; the first horizon appears. |
| `WEAVE-08-B` | 2 / 0.52 | `PAGE-08-B` | Mr. Quill waits at a fork; Noah must choose which page to turn. | The fork becomes a road; Quill lowers his red pen and follows at a distance. |
| `WEAVE-08-C` | 3 / 0.82 | `PAGE-08-C` → `PAGE-08-D` | Turn the next page first; the ending begins only after that turn. | The blank page fills with Noah's handwriting; the book becomes a doorway of dawn light. |

**Starting queue**

`FIRST`-1 → `FIRST`-1 → `FIRST`-1 → `FIRST`-1 → `NEXT`-1 → `NEXT`-1 → `CHOICE`-1 → `CHOICE`-1 → `BLANK`-1 → `NEXT`-1 → `NEXT`-1 → `CHOICE`-1 → `CHOICE`-1 → `NEXT`-1 → `NEXT`-1 → `BLANK`-1 → `BLANK`-1 → `BLANK`-1

**Intended solution (solver-verified):** 10 folds, 15 draws, 10 merges, 4 binds, maximum tray occupancy 12/12. One canonical plan: draw FIRST t1 → draw FIRST t1 → draw FIRST t1 → draw FIRST t1 → draw NEXT t1 → draw NEXT t1 → draw CHOICE t1 → draw CHOICE t1 → draw BLANK t1 → draw NEXT t1 → draw NEXT t1 → draw CHOICE t1 → merge two NEXT t1 → t2 → draw CHOICE t1 → bind PAGE-08-C → draw NEXT t1 → merge two FIRST t1 → t2 → draw NEXT t1 → merge two FIRST t1 → t2 → merge two FIRST t2 → t3 → bind PAGE-08-A → merge two CHOICE t1 → t2 → merge two CHOICE t1 → t2 → merge two CHOICE t2 → t3 → bind PAGE-08-B → merge two NEXT t1 → t2 → merge two NEXT t1 → t2 → merge two NEXT t2 → t3 → bind PAGE-08-D.

**Psych rationale:** Culmination: combine every mastered idea in the finale (need: competence/curiosity; principle: goal gradient and clear cause-and-effect; evidence strength: Limited / Heuristic). Star mastery is optional and never gates the next book.

**Data-format conformance:** `id=BOOK-08`, `level_id=LVL-04-02`, `chapter=CH-04`, `world=WLD-08`, `tier=Expert`, `type=finale`, `par=10`, 4 pages, 3 gates, 18 queue items; validated by `tools/verify_books.py`.

## 5. Content pipeline

1. **Author:** copy a book template in `data/books.json`; choose 3-5 threads with glyphs, 4 pages (unique thread+tier), a queue covering base leaves plus 0-4 decoys, 3 gates and clues, par automatically checked.
2. **Validate:** run `python tools/verify_books.py`. It must exit PASS with four binds, min folds equal to par, max tray ≤12 and all star boundaries correct.
3. **Check narrative:** every gate clue must be derivable from scene and dialogue; every beat must exist in `narrative.md` and be ≤2 short lines; mystery boxes must remain planted/recalled/answered.
4. **Human play check:** one designer plays without hints, one tester plays with hints, one accessibility tester plays sound-off/reduced-motion; record time, folds, jam and clue comprehension.
5. **Accept:** book passes validator, reading-level check, accessibility smoke and target duration within ±25%; add to `levels.md` and rebuild traceability and asset prompts.

**Rejection criteria:** unsolvable within 12 slots; solver min folds ≠ par; any star boundary unreachable; queue supply insufficient or ambiguous duplicate (thread, tier) pages; clue not derivable; decoy count >4; target time outside 8-20 minutes; any beat >2 lines; any hint disagrees with solver.

**Production rate estimate:** 1 complete book-world (data, beats, layer briefs, puzzle validation, play check) per 1-1.5 weeks for one designer plus part-time art/QA (`ASM`, validate in vertical slice). Art production is the critical path, not JSON.

**Versioning and rollback:** `storybook-schema/1`; content revision stored in build metadata; a bad book is rolled back by shipping the previous validated `books.json` bundle. Since the game is offline and local-bundled, a store patch is the rollback mechanism; no server kill switch is needed.

## 6. Post-launch content

**N/A — no live-ops calendar (`DEC-017`).** The launch is a complete 8-book premium game. Weeks 1-12 after launch are support, balance patches and bug fixes only. An optional paid expansion of two new books (`BOOK-09..BOOK-10`) requires a new DEC, new narrative and art budget, updated policy/disclosures and a fresh ethics audit before production; it is not part of launch scope.

## 7. Level acceptance criteria
- [x] Every book has an ID, tier, type, intended solution and exact star thresholds.
- [x] Every launch book passes the automated solver replay: `tools/verify_books.py` PASS 8/8.
- [x] All 8 books required by Standard are specified in full detail above.
- [x] Every hint comes from the same validated rule model as the solution; no hand-authored hint can disagree.
- [x] Difficulty curve shows sawtooth ramps and relief books (`BOOK-04`, `BOOK-06`).
- [x] No book requires a paid hint or purchase; there are no purchases.
- [x] Relax/relief books have no fail state and no new rule.
- [ ] Target durations are validated in playtest within tolerance — **HOLD — awaiting prototype test results**.
- [x] All content is checked for solvability, soft locks and broken data; hint and jam rules are specified.

## 8. Compliance note
This file satisfies `modules/level-content-design.md` for the Standard preset: structure, difficulty curve, data format, eight full examples, pipeline, post-launch N/A reason and checklist. All tables are generated from `data/books.json`, so counts and IDs match the solver and asset documents. The unchecked acceptance item is empirical timing evidence, recorded as `HOLD` rather than claimed.
