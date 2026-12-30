# Release, Legal and Production

Owns platform policy, store and launch assets, soft launch, privacy/legal, licences, IP clearance, production plan, roles, milestones, budget assumptions and the 90-day post-launch plan. Standard preset = checklist-level outputs. Policy rules and sources live in [`registers/policy-register.md`](registers/policy-register.md); risks live in [`registers/risk-register.md`](registers/risk-register.md); open questions in [`registers/open-questions.md`](registers/open-questions.md); decisions in [`registers/decision-log.md`](registers/decision-log.md). Nothing in this file claims a store submission, legal clearance or build has happened.

## 1. Policy summary

- **Business model:** premium one-time purchase; no ads, IAP, subscription, live operations, notifications, accounts, cloud save or runtime analytics (`DEC-008`, `DEC-017`).
- **Target platforms:** Android 9+ (Google Play), iOS 15+ (App Store), Windows 10/11 x64 (Steam); landscape.
- **Policy register:** 14 rows `POL-001..POL-014` with real policy URLs, check date 2026-12-30, conservative value, owner and review date 2027-03-30. Key rules: current target API/SDK at submission; "no data collected/shared" declarations; child-directed treatment; IARC/PEGI/ESRB questionnaire; paid-app pricing; Steam store assets and content survey; COPPA/GDPR/CCPA baseline. **Verify current platform policy before every submission.**
- **Age rating target:** ESRB **Everyone**, PEGI **7**, IARC **7+** with "Mild Fantasy Peril" descriptor; no violence, blood, language, gambling, horror, romance, ads, purchases, UGC, external links or data sharing. Exact rating depends on the current questionnaire; complete honestly (`POL-004`, `POL-008`, `POL-012`).
- **Child-directed status:** yes, designed for ages 8-12 and family co-play; treat as child-directed on all stores (`POL-003`). No social pressure, purchase prompt, external link, free-text input, behavioural advertising or unnecessary data collection exists.

## 2. Production plan and scope

### 2.1 Scope and cut list

| Stage | In scope | Exit |
|---|---|---|
| **Prototype** | `BOOK-01` greybox press + 4-layer diorama + 3 weaves + 12-step tutorial + result; stub hub and shelf | Gate 4 five-player test PASS (currently `HOLD — awaiting prototype test results`) |
| **Vertical slice** | `BOOK-01..02`, full hub with `RMS-01..02`, full UI shell, settings/accessibility, save, Region 1 audio, one platform build (Android) + Windows editor | 5-external-player round; performance budget measured on low-end Android; asset pipeline proven |
| **MVP / 1.0 launch** | 8 books (4 chapters), 32 page cards, 24 gates, 28 story beats, 21 screens, 5 rooms, 4 trinkets, 8 keepsakes, 12 characters, 206 base visual assets, 159 animations, 53 SFX bases, 22 music tracks, English, full accessibility, Android/iOS/Windows builds, store assets | All release-gate checks in §7 |
| **Cut list (not in 1.0)** | `BOOK-09..10` expansion, additional launch languages, voice-over, photo mode, cloud save, daily puzzle, seasonal events, multiplayer/social, extra store key arts, physical merchandise | Any inclusion requires a new DEC, scope/budget update, traceability and ethics review |

**Post-launch backlog (no live ops):** Patch 1.0.1 — bug fixes and accessibility refinements from reviews; Patch 1.1 — optional quality update (replay chapter select polish, additional language pack only if funded, extra save slot only if evidence supports); expansion 1.2 — optional paid two-book pack only if `OQ-015` is approved. No limited-time events, timers, battle passes or notification campaigns.

### 2.2 Definition of done

- **Feature:** requirement + acceptance criterion + implementation + test ID + docs updated; domain logic covered by EditMode test; all input modes and accessibility modes checked; no P0/P1 defect; ethics impact checked; traceability row updated.
- **Book/level:** `tools/verify_books.py` PASS; star boundaries, jam states, hints and weave orders validated; 3 beats authored/skippable; 4-layer art + restored overlay + NPC + keepsake + audio implemented; playtest time within ±25% of target; 3★ achievable within par.
- **Screen:** 21-screen spec fields met; all states and edge cases tested at 5 resolutions and 150% text; keyboard/gamepad focus order and screen-reader labels verified; real IDs for art/animations/sounds; Back/debounce/focus loss tested.
- **Asset:** full `AST-` contract row with acceptance check; generated/commissioned output reviewed in-engine; source file retained; licence/provenance recorded; proper atlas/pivot/import; no `TEMP-ASSET`; prompt row exists with zero coverage gap.
- **Build:** reproducible from tagged commit; content/asset/localization validators pass; EditMode/PlayMode/smoke pass; artifact audit confirms no debug menu, cheat strings, `TEMP-ASSET`, network permission or SDK; build metadata/hash recorded.

### 2.3 Roles and responsibilities (RACI-style)

| Role | Deliverables | Approval authority | R/A/C/I |
|---|---|---|---|
| Product owner / game designer | Profile, mechanics, levels, economy, narrative direction, scope and cuts | Scope, feature sign-off, final priorities | **A/R** for design and scope; C on art/audio; I on technical |
| Unity developer / technical lead | Technical plan, domain, save, input, content pipeline, builds, performance | Architecture, technical feasibility, release strip | **R** for implementation; A for technical release checks; C on design changes |
| 2D/UI artist / art director | Art direction, 206 base assets, 2.5D look, store art, animation sheets | Visual style, asset acceptance, in-engine look | **R** for art; A for art acceptance; C on UI/levels |
| UI/UX and accessibility lead | Screen specs, components, layout, accessibility matrix, focus order, localization readiness | Accessibility and usability acceptance | **R** for UI/a11y; A for a11y tests; C on art/audio |
| Audio designer | 53 SFX bases, 22 music tracks, mix, haptics spec, loudness | Audio identity, mix acceptance | **R** for audio; A for audio acceptance; C on animation timing |
| QA lead / playtest coordinator | Test plan, 100 cases, device matrix, playtest sessions, defect triage, release evidence | Pass/fail evidence, blocking defects | **R** for QA; A for test evidence; C on design changes |
| Producer | Schedule, budget, vendors, risk and dependency tracking, milestone reports | Milestone readiness, escalation | **A/R** for delivery plan; C on all; I on status |
| Legal / privacy reviewer | Policy register, privacy/children review, licences, IP/trademark check, ratings, terms/support | Legal/privacy sign-off, store declarations | **R** for legal review; A for legal sign-off; C on scope/marketing |

Small-team note: one person may hold multiple roles, but the **A** for product, technical, art, accessibility, QA and legal must be explicitly assigned in the project charter before build starts; the same person cannot self-approve legal/privacy alone.

### 2.4 Milestones (`ASM`; durations overlap)

| Milestone | Duration | Deliverables | Exit criteria / dependencies |
|---|---|---|---|
| M0 — Design baseline sign-off | 2 weeks | This package: Gates 1-3, 5 and 6 plan, registers, asset prompts, test plan | All deliverables Written/N/A; P0/P1 design gaps closed; assumptions/OQs accepted; `GAME-DESIGN.md` self-check PASS |
| M1 — Prototype | 4 weeks | `BOOK-01` greybox in Unity, stub hub, 5-player Gate 4 session | Gate 4 PASS or REVISE with fix plan; depends on M0 and OQ-004 recruitment |
| M2 — Vertical slice | 8 weeks | `BOOK-01..02`, full hub, 2 rooms, full UI shell/settings/accessibility, save, Android + Windows builds | External playtest round; low-end Android performance measured; asset pipeline and data import proven; depends on M1 |
| M3 — Content production | 16 weeks | `BOOK-03..08` worlds, page cards, covers, NPC sheets, music/SFX, story beats, all rooms/trinkets | All 8 books pass `verify_books.py`; 100 test cases implemented; asset coverage 100%; mid-production playtest; depends on M2 |
| M4 — Beta, accessibility and content lock | 6 weeks | Feature complete, content complete, localization-ready text, full accessibility pass, closed beta 25-50 players, store assets first pass | Zero open P0/P1; 30-minute soak on low-end Android; 5-player content round; licence/IP review first pass; depends on M3 |
| M5 — Soft launch | 3 weeks | Store-page soft launch in 2-4 test markets (Canada, Australia, New Zealand — `ASM`), support/Crash console monitoring, opt-in beta survey | 2-4 week window; crash-free ≥99.5%, refund rate <3%, store rating ≥4.3, voluntary Thank You ≥80%; proceed/tune/fix/stop decision recorded in DEC; depends on M4 |
| M6 — Launch readiness and worldwide launch | 3 weeks | Final store assets/copy/ratings/privacy declarations, launch builds, support macros, launch checklist | All release gates PASS; policy rows re-verified within 30 days; legal/privacy sign-off; depends on M5 decision |
| M7 — Post-launch 90 days | 90 days | Hotfixes, patch 1.0.1, review response, expansion decision | Zero open P0/P1; weekly review for first 4 weeks, then fortnightly; depends on launch |

Total planning envelope: **9-12 months** (`ASM-021`), refined after vertical slice and vendor quotes.

### 2.5 Budget assumptions (`ASM`, verify with vendors)

| Cost line | Low estimate | High estimate | Basis / notes |
|---|---|---|---|
| People (design, Unity, art/UI, audio part-time, QA part-time, producer part-time) | $125,000 | $170,000 | 9-12 months, small team, regional rates vary widely; biggest line |
| External art/asset production support | $20,000 | $28,000 | Only if internal art capacity is below 206 assets + 25 sheets; commission or AI-assisted with human review and recorded provenance |
| Audio commission, mix and mastering | $6,000 | $10,000 | 22 tracks/stems + 132 SFX variants; part internal |
| Tools, fonts, software licences, LFS storage | $2,000 | $4,000 | Fonts are OFL free; Unity licence tier depends on company revenue; design tools and storage |
| QA devices and device farm | $3,000 | $5,000 | Low/mid/high Android, notched phone, iPhone, Windows test machine, gamepad |
| Store fees and legal/privacy review | $2,000 | $6,000 | Google $25, Apple $99/year, Steam $100; independent legal review of privacy/terms/IP |
| Marketing, store art, trailer editing, launch materials | $5,000 | $10,000 | No paid user acquisition assumed at launch; festival submissions and organic community |
| Contingency (10-15%) | $17,000 | $27,000 | Art world scope, device/performance or policy surprises |
| **Total** | **$180,000** | **$260,000** | Planning only; no quotes or commitments exist |

### 2.6 Build-start gate

Build starts only when: (1) this design baseline is signed off in §7; (2) every P0/P1 design gap is closed or explicitly accepted; (3) the Gate 4 pass criteria and 5-player recruitment plan are agreed (`OQ-004`); (4) the exact Unity LTS/package versions are pinned (`OQ-005`); (5) the target platform list is confirmed (`OQ-002`); (6) roles and approvers in §2.3 are named; (7) any scope change after sign-off goes through the Decision Log and re-runs affected requirements/tests. Current status: design package complete; prototype not built; build-start gate is **HOLD** on sign-off and OQ confirmations.

## 3. Store and launch assets

### 3.1 Store requirements checklist

| Platform | App icon | Feature/cover image | Screenshots | Video | Short/long description | Keywords/category | Age rating | Submission notes |
|---|---|---|---|---|---|---|---|---|
| Google Play | 512×512 32-bit PNG icon; adaptive foreground/background 432×432 with 66% safe zone (`AST-STORE-001`, `002`) | 1024×500 PNG/JPEG, no alpha (`AST-STORE-003`) | 2-8 phone screenshots, 16:9 1920×1080 landscape; use 6 (`AST-SHOT-001..006`) | Optional 30 s preview (`AST-VIDEO-001`) | Title ≤30 chars, short ≤80 chars, full ≤4000 chars | Category: Adventure; secondary Puzzle/Casual; keywords below | IARC questionnaire; treat as child-directed (`POL-003`, `POL-004`) | App bundle AAB, data safety "no data collected/shared", content rating, target API current (`POL-001`, `POL-002`); verify current platform policy |
| Apple App Store | 1024×1024 PNG icon (`AST-STORE-001`) | N/A — screenshots carry first impression | 6.7" and 6.5" landscape screenshots; 6 images (`AST-SHOT-001..006`) at required pixel sizes | Optional 15-30 s app preview (`AST-VIDEO-001`) | Title ≤30 chars, subtitle ≤30 chars, description ≤4000 chars | Categories: Adventure, Puzzle | Current age-rating questionnaire (`POL-008`) | App privacy "Data Not Collected"; no tracking; no third-party SDKs; build with current SDK (`POL-006`, `POL-007`); verify current platform policy |
| Steam | N/A — capsule art supplies identity | Capsules: header 920×430 (`AST-STORE-004`), small 462×174 (`005`), main 1232×706 (`006`), vertical 748×896 (`007`), library 600×900 (`008`); library hero 3840×1240 (`009`); press key art 1920×1080 (`010`) | At least 5 real 1920×1080 screenshots; use 6 (`AST-SHOT-001..006`) | Optional 30 s trailer (`AST-VIDEO-001`) | Short ≤300 chars, long description, feature bullets | Action/Adventure, Casual, Indie; Story Rich, Puzzle, Cozy | Steam content survey: mild fantasy peril only (`POL-011`) | Coming-soon page, capsules, system requirements, no mature content; verify current platform policy (`POL-010`, `POL-011`) |

- **Size limits:** keep all generated PNGs under 8 MB each (source masters may be larger and kept out of the repo); store screenshots under 3 MB each; platform-specific hard limits are checked in the store console at upload and recorded in the policy register if they change.
- **Locale variants:** launch English only; all store copy, screenshots and captions in English. If additional languages are added after launch (`OQ-010`), localize store metadata, screenshots and trailer captions for each language.
- **Owner:** Release manager owns submission; art director owns store art; producer owns file delivery and naming; legal reviewer approves claims and ratings.

### 3.2 Store asset file list

| File name | Asset ID | Dimensions | Format | Size target | Locale variants | Owner |
|---|---|---|---|---|---|---|
| `store_icon_1024.png` | `AST-STORE-001` | 1024×1024 | PNG, RGB | ≤ 2 MB | None (symbol) | Art director |
| `store_adaptive_fg_432.png` | `AST-STORE-002` | 432×432 | PNG, RGBA | ≤ 1 MB | None | Art director |
| `store_play_feature_1024x500.png` | `AST-STORE-003` | 1024×500 | PNG/JPEG, RGB | ≤ 1 MB | Text overlay in layout for future locales | Art director |
| `store_steam_header_920x430.png` | `AST-STORE-004` | 920×430 | PNG, RGB | ≤ 2 MB | Wordmark overlay in layout | Art director |
| `store_steam_small_462x174.png` | `AST-STORE-005` | 462×174 | PNG, RGB | ≤ 1 MB | Wordmark overlay | Art director |
| `store_steam_main_1232x706.png` | `AST-STORE-006` | 1232×706 | PNG, RGB | ≤ 3 MB | Wordmark overlay | Art director |
| `store_steam_vertical_748x896.png` | `AST-STORE-007` | 748×896 | PNG, RGB | ≤ 2 MB | Wordmark overlay | Art director |
| `store_steam_library_600x900.png` | `AST-STORE-008` | 600×900 | PNG, RGB | ≤ 2 MB | Wordmark overlay | Art director |
| `store_steam_hero_3840x1240.png` | `AST-STORE-009` | 3840×1240 | PNG, RGB | ≤ 6 MB | Wordmark overlay | Art director |
| `store_press_keyart_1920x1080.png` | `AST-STORE-010` | 1920×1080 | PNG, RGB | ≤ 4 MB | Wordmark overlay | Art director |
| `shot_01_bindery.png` | `AST-SHOT-001` | 1920×1080 | PNG, RGB | ≤ 3 MB | Captions by locale | QA lead |
| `shot_02_weave.png` | `AST-SHOT-002` | 1920×1080 | PNG, RGB | ≤ 3 MB | Captions by locale | QA lead |
| `shot_03_kingdom_restored.png` | `AST-SHOT-003` | 1920×1080 | PNG, RGB | ≤ 3 MB | Captions by locale | QA lead |
| `shot_04_glass_weave.png` | `AST-SHOT-004` | 1920×1080 | PNG, RGB | ≤ 3 MB | Captions by locale | QA lead |
| `shot_05_margin.png` | `AST-SHOT-005` | 1920×1080 | PNG, RGB | ≤ 3 MB | Captions by locale | QA lead |
| `shot_06_library.png` | `AST-SHOT-006` | 1920×1080 | PNG, RGB | ≤ 3 MB | Captions by locale | QA lead |
| `trailer_30s_1080p.mp4` | `AST-VIDEO-001` | 1920×1080 | MP4, H.264, stereo | ≤ 60 MB | Captions by locale | Producer |

### 3.3 Store copy and metadata

- **Title:** Bookstore Merge — The Library of Unwritten Worlds
- **Short description (Google Play, ≤80 chars):** "Merge torn pages. Step into living books. Outwrite the Silence." (64 characters including spaces)
- **App Store subtitle (≤30 chars):** "Mend books. Step inside." (24 characters)
- **Steam short description (≤300 chars):** "A cozy 2.5D story-puzzle adventure. Merge loose story leaves into pages, bind them into unfinished books, and step inside miniature worlds to weave each story back together before the Silence erases it. Restore your grandmother's bookshop, one living book at a time." (267 characters)
- **Long description:** "Noah inherits his grandmother's curious old bookshop — and a blank book with no title. Inside the shop, unfinished stories have come loose: torn leaves, missing pages and worlds fading into silence. Draw and merge matching leaves into Story Pages, bind four pages to open each book, then step through the doorway into a hand-painted 2.5D diorama. Meet its characters, place your crafted pages in the right gaps and order, and watch the fog lift, clocks turn, lanterns wake and colours return. Across four chapters and eight storybook worlds, you'll restore the shop room by room, collect keepsakes, and discover that the blank book is Noah's own story — waiting for its last line. A gentle, complete premium adventure with no ads, no in-app purchases and no timers."
- **Feature bullets:** "Merge, bind and step inside 8 living book-worlds"; "Solve Story Weaves by reading the scene, not by guessing"; "Restore a candlelit bookshop, one room at a time"; "A complete premium story — no ads, no purchases, no timers"; "Designed for ages 8+ with free hints, no fail states and full sound-off/reduced-motion support"; "A warm cast of characters, 28 short story beats and three authored endings".
- **What's New template:** "Patch {version} — {one-line summary}. Fixes: {list}. Accessibility: {list}. Thank you for reading with us." No fake urgency, no promises about retention or revenue.
- **Keywords:** cozy puzzle, storybook adventure, merge puzzle, book restoration, narrative puzzle, family friendly, 2.5D adventure, no ads, offline game.
- **Category:** Adventure (primary); Puzzle (secondary); Indie/Story Rich tags on Steam.
- **Competitor differentiation (truthful):** merges crafting and diorama exploration into one loop where player-made pages visibly heal a world; complete premium package with no ads, IAP, timers, energy, loot boxes or daily-pressure systems. Do not claim a category first or guaranteed uniqueness; formal similarity/trademark check is `OQ-007`.

### 3.4 Preview video storyboard (30 seconds)

| Time | Visual (real build capture unless noted) | On-screen text | Audio / music | Purpose |
|---|---|---|---|---|
| 0.0-3.0 s | Tight shot: two torn leaves fold into a glowing tier-2 page, then snap into the Contents Card | "Some books are missing their story." | Soft paper fold + `SFX-BIND-005`; `MUS-002` opening | Hook in first 3 seconds; show core merge |
| 3.0-7.0 s | Binding Press full view: draw, merge, bind the fourth page; book opens into a doorway of light | "Mend the pages. Open the door." | `SFX-BIND-012`, `SFX-BIND-010`; transition to `MUS-003` | Explain the two-step promise |
| 7.0-12.0 s | `WLD-01` fogbound cove: Noah walks, interact tear, Story Weave places "The Turning Wind" then "The Sail at Dawn"; fog lifts and ship sails | "Step inside. Put the story back in order." | `SFX-WORLD-004`, `SFX-WORLD-006`; `MUS-011` Heart Stem enters | Show world restoration payoff |
| 12.0-17.0 s | Fast but legible montage of `WLD-02` clocktower, `WLD-03` lantern kingdom, `WLD-05` glass city, `WLD-06` night market restoring | "Eight miniature worlds. Each one remembers you." | World theme fragments crossfaded, 0.8 s each | Show visual variety and scope |
| 17.0-22.0 s | Hub: restored rooms light up; books fly to shelf; Keepsake found; Blank Book turns "Ready" | "Restore Grandma's shop. Discover the blank book." | `SFX-UI-009`, `MUS-001` warm swell | Show hub ownership and mystery |
| 22.0-27.0 s | `WLD-08` blank-page dawn; Noah and Scribble; three ending-line cards shown briefly; Quill lowers his pen; library doors open | "Some books tell stories. Some create worlds." | `MUS-010` to `MUS-019`, gentle swell | Pay off the tagline and emotional stakes; **no spoiler** of which ending is picked |
| 27.0-30.0 s | Logo lockup `AST-UI-060` on candlelit bookshop background; "Out now" only when true | "Bookstore Merge — The Library of Unwritten Worlds. Out now on Android, iOS and Steam." (only when live) | Final chord of `MUS-019` | Clear brand, platforms, call to action with no fake urgency |

### 3.5 Screenshot plan (6 images, 1920×1080, real gameplay only)

| Order | Asset ID | Scene | Caption | Feature proved |
|---|---|---|---|---|
| 1 | `AST-SHOT-001` | `BOOK-01` Binding Press, three pages bound and one tier-2 leaf mid-drag, tutorial hint off, lush page art | "Merge torn leaves into the pages a story needs." | Core merge/bind loop, readability, page art |
| 2 | `AST-SHOT-002` | `WLD-02` Story Weave at the sparrow perch, one frame filled, clue visible, Tock and Noah in the restored-third rain city | "Step inside and put the missing pages in order." | 2.5D diorama, Story Weave, character |
| 3 | `AST-SHOT-003` | `WLD-03` fully restored castle with dream creatures and Lumi thanking Noah | "Watch every world remember its colour." | Restoration payoff, visual identity |
| 4 | `AST-SHOT-004` | `WLD-05` two-page final weave with "The Thaw" then "The Promise", glass key page waiting | "Every book has its own logic to discover." | Later-game complexity, two-page gate, hint availability |
| 5 | `AST-SHOT-005` | `WLD-07` Margin refuge with rescued doors and the Stray wearing the paper crown | "Meet characters who were waiting to be remembered." | Relatedness, story stakes, hub/world link |
| 6 | `AST-SHOT-006` | Post-game hub, all 8 covers and rooms restored, Quill reading by the window, Blank Book open with `ENDING-01` bookplate | "Restore the shop. Write the last line." | Long-term ownership, final promise without misleading content |

Screenshot rules: no fake UI, no text baked into gameplay art, captions added in the layout tool outside the build frame, no misleading reward previews, first screenshot shows the core merge rather than a logo or cinematic.

## 4. Soft launch, launch and 90-day plan

### 4.1 Soft launch (Standard checklist, `ASM`)

- **Window:** 2-4 weeks (minimum 2, extend if sample is small) in 2-4 English-speaking test markets: Canada, Australia, New Zealand (suggested; confirm store availability and pricing).
- **Sample:** at least 300 paid installs or 4 weeks, whichever comes first; voluntary opt-in feedback survey linked from store support page (no in-game telemetry or accounts).
- **Metrics (platform consoles and voluntary feedback only):** crash-free sessions (Android vitals / App Store / Steam crash console), ANR rate, refund rate, store rating/review sentiment, completion of first 30 minutes from voluntary survey, Thank You Test yes/no, accessibility feedback, support tickets. No in-game analytics events exist, so funnels are qualitative/voluntary, not event telemetry.
- **Decision gates:**

| Decision | Criteria (`ASM`) | Action |
|---|---|---|
| Proceed | Crash-free ≥99.5%, refunds <3%, store rating ≥4.3, voluntary Thank You ≥80%, no P0/P1 | Submit worldwide launch build with no scope change |
| Tune | Crash-free ≥99.5% but rating 4.0-4.3 or Thank You 65-79% or tutorial complaints | Fix top 2 issues, retest with 5 players, extend soft launch 1-2 weeks, then re-evaluate |
| Fix | Any P0/P1, crash-free <99.5%, refunds ≥3%, rating <4.0 or Thank You <65% | Stop rollout, fix, rebuild, re-run release checks and restart soft launch |
| Stop | Core promise rejected (Thank You <50% or repeated "chore/confusing" feedback) | Pause launch; return to design with a new DEC; do not add pressure or monetization |

### 4.2 Launch/update checklist

- [ ] All store assets, screenshots, trailer and metadata ready in every launch language and platform format.
- [ ] Privacy policy URL, support URL, terms/EULA (if store requires) and data-safety/App Privacy declarations complete and consistent with "no data collected".
- [ ] Age-rating questionnaires complete on all platforms; descriptors match content; child-directed status set.
- [ ] Current policy rows `POL-001..POL-014` reviewed within 30 days of submission; any change reflected in requirements/tests and Decision Log.
- [ ] Release build artifact audit confirms no debug menu, cheats, `TEMP-ASSET`, network permission or third-party SDK.
- [ ] Soft-launch metrics meet Proceed or accepted Tune outcome recorded in Decision Log.
- [ ] Support macros/FAQ, refund path, review-response templates and incident process ready.
- [ ] All release gates in §7 PASS; handoff sign-off in §7 complete.
- [ ] Hotfix and store-patch rollback plan rehearsed with previous approved build available.

### 4.3 90-day post-launch plan

| Window | Focus | Activities | Rollback / change control |
|---|---|---|---|
| Weeks 1-2 | Stability | Monitor store crash/ANR consoles, support inbox and reviews daily; hotfix only P0/P1 or high-frequency P2; respond to reviews within 3 business days (`ASM`) | Hotfixes are save-compatible store patches; revert to previous approved build if crash-free drops or save regression appears |
| Weeks 3-4 | Tune from evidence | Fix top usability/accessibility issues from voluntary feedback and reviews; adjust only presentation/tutorial copy, never add pressure | Any change re-runs affected tests and ethics audit; keep v1 save readable |
| Weeks 5-8 | First quality patch 1.1 | Optional polish: accessibility refinements, photo/collection viewing convenience, language pack only if funded and tested; no live-ops events, no paid-only progress | Stage rollout; previous build available; patch notes honest; no forced update breaking saves |
| Weeks 9-12 | Second update evaluation and satisfaction review | Review store rating, Thank You trend, support themes, expansion interest; decide `OQ-015` with evidence; publish retrospective in Decision Log | Expansion requires new DEC, budget, content validation, disclosure and ethics audit; no remote kill switch exists, store patch is the rollback |

No seasonal events, FOMO countdowns, daily streaks, notification campaigns or paid boosts are planned. Review responses are polite, specific and never argue with the player. Any privacy/purchase/ad-policy incident (none expected) would follow the incident process in §5.7.

## 5. Legal, privacy and compliance

### 5.1 Ethics and policy summary

`ethics-audit.md` contains `ETH-001..ETH-034` across all 21 checks `EQ-01..EQ-21`, all **PASS**, **0 open FIX**. No mechanic launches with an open FIX; any feature, copy, price or screen change that affects ethics re-runs the affected rows. Compliance sign-off owner: Legal/privacy reviewer (pending, design level).

### 5.2 Privacy policy and data inventory

**No developer-operated personal data collection exists.** The game has no accounts, ads, analytics, crash-reporting SDK, cloud save, social features, external links, location, contacts, microphone, camera or photos access. Store consoles provide aggregate crash/ANR and sales reports to the developer, not linked to a user by the game.

| Data item | Purpose | Required? | Legal basis | Collected from | Shared with | Retention | Deletion method | Consent category | Child rule |
|---|---|---|---|---|---|---|---|---|---|
| Local `save.json` / `save.bak`: book progress, stars, Lamplight, rooms, trinkets, keepsakes, beats seen, ending line, tutorial flags, settings | Resume local gameplay and remember accessibility/audio preferences | Yes for save; settings stored locally | N/A — processed only on the player's device, no developer access | The player's device | No one | Until player uninstalls or clears app data | Uninstall app or "Clear data" in device settings | N/A — no consent or analytics | Contains no personal data, no advertising ID, no account; child-safe by design |
| Optional support email/feedback content, if a parent/player chooses to email support | Help with a problem or voluntary feedback | No | Consent by choosing to send; parent/guardian for minors | Player/parent email client (outside the game) | Support inbox only; not used for marketing | Delete within 30 days after issue closes (`ASM`, verify with legal) | Request deletion via support contact | N/A — outside game | Minors guided to ask a parent before contacting support |
| Store-console aggregate crash/ANR and sales reports | Stability and business monitoring | Platform-provided | Platform terms; aggregate, not linked by the game | Google Play Console / App Store Connect / Steamworks | Developer team only | Platform retention | Platform process | N/A | No behavioural ads or profiles |

- **Privacy policy outline:** what is processed (local save only; optional support email; aggregate store reports), why, where it stays, how long, rights (access/deletion/contact), children's section (no personal data, no ads, no purchases in game, no external links), third parties (platform stores only), changes notice, support contact. Support contact is nominated by the release manager before store submission; no invented email appears in this package.
- **Consent flow:** N/A — no in-game consent is required because no analytics, ads, tracking or personal data collection exists. Choosing to email support is an out-of-game consent action by the sender.
- **Regional review:** legal counsel verifies GDPR, UK GDPR, CCPA/CPRA, COPPA (under-13), platform data-safety/family rules and any local child-privacy requirements before launch (`POL-013`, `POL-014`). The conservative design collects nothing, which minimizes risk but does not replace legal review.

### 5.3 Children's rules

- Child-directed treatment on Google Play, App Store Kids-adjacent settings and Steam content survey as applicable; no ads, no IAP, no external links, no account, no UGC, no chat, no free-text input, no social sharing, no push notifications, no location/contacts/camera/microphone.
- The final-line choice is one of three authored lines (`ENDING-01..03`), not free text; no personal expression is transmitted or stored outside the local bookplate key.
- No parent gate is required in-game because there is nothing to purchase, link out to or consent to inside the build. The platform store transaction happens before download; support contact is outside the app and parents are advised to supervise minors' emails.
- Characters never beg, scold, guilt or pressure; no timers or streak loss; The Silence is an absence; Quill is courteous; the story has closure.

### 5.4 Ad and IAP disclosures

**No ads, no in-app purchases, no subscriptions.** Store listing states "No ads · No in-app purchases · No timers" truthfully. There are no banner, interstitial or rewarded placements, no remove-ads product, no hint packs, no loot boxes, no currencies sold for money. Store price is shown by the platform; refunds follow platform policy. Nothing in this package names an ad vendor, network or mediation tool because none is used.

### 5.5 Licence register

| Asset / Package ID | Name | Author / source | Type | Licence | Commercial use? | Attribution? | Modification? | Proof / link | Verification date |
|---|---|---|---|---|---|---|---|---|---|
| `AST-FONT-001` | Fraunces | Undercase Type / Google Fonts | Font | SIL Open Font License 1.1 | Yes | Not required in-game; licence text kept in credits/package | Yes, OFL terms; reserved font names respected | https://fonts.google.com/specimen/Fraunces; OFL text stored with font at bootstrap | 2026-12-30 |
| `AST-FONT-002` | Atkinson Hyperlegible | Braille Institute / Google Fonts | Font | SIL Open Font License 1.1 | Yes | Not required in-game; licence text kept in credits/package | Yes, OFL terms; reserved font names respected | https://fonts.google.com/specimen/Atkinson+Hyperlegible; OFL text stored with font at bootstrap | 2026-12-30 |
| `UNITY-6000-LTS` | Unity Editor 6000.0 LTS | Unity Technologies | Tool / engine | Unity Companion License and editor terms | Yes, subject to Unity seat/revenue terms | Per Unity terms | Per Unity terms | https://unity.com/legal | 2026-12-30 |
| `PKG-URP2D` | Universal Render Pipeline (2D Renderer) | Unity Technologies | Code package | Unity Companion License | Yes within Unity project | No | Per Unity terms | Unity Package Manager documentation; pinned in manifest at bootstrap | 2026-12-30 |
| `PKG-INPUT` | Input System | Unity Technologies | Code package | Unity Companion License | Yes within Unity project | No | Per Unity terms | Unity Package Manager; pinned at bootstrap | 2026-12-30 |
| `PKG-LOCALIZATION` | Localization | Unity Technologies | Code package | Unity Companion License | Yes within Unity project | No | Per Unity terms | Unity Package Manager; pinned at bootstrap | 2026-12-30 |
| `PKG-ADDRESSABLES` | Addressables | Unity Technologies | Code package | Unity Companion License | Yes within Unity project | No | Per Unity terms | Unity Package Manager; pinned at bootstrap | 2026-12-30 |
| `PKG-TEST` | Unity Test Framework | Unity Technologies | Code package | Unity Companion License | Yes within Unity project | No | Per Unity terms | Unity Package Manager; pinned at bootstrap | 2026-12-30 |
| `PKG-TMP` | TextMeshPro (UGUI) | Unity Technologies | Code package | Unity Companion License | Yes within Unity project | No | Per Unity terms | Unity Package Manager; pinned at bootstrap | 2026-12-30 |
| `TOOL-PY` | Python 3.12 standard library | Python Software Foundation | Tool (design validation, not shipped) | PSF License | N/A — tool only | N/A | N/A | https://docs.python.org/3/license.html | 2026-12-30 |
| `ART-GEN` | 206 base visual assets / 25 sheets (`AST-*`, `ANM-CHAR-*`) | Project-owned; generated or commissioned per `asset-engine.md` | Art | Project-owned original work; AI/commission provenance to be recorded per asset (`OQ-008`) | Yes | No | Yes | Asset register and production log; human review required before acceptance | 2026-12-30 |
| `AUD-GEN` | 132 SFX variants + 22 music tracks/stems (`SFX-*`, `MUS-*`) | Project-owned; generated or commissioned original compositions | Audio | Project-owned original work; AI/commission provenance to be recorded (`OQ-008`) | Yes | No | Yes | `animation-audio.md`; loudness and originality review required | 2026-12-30 |

Any replacement library, sound pack, font, plugin or commission must be added here with proof and date before it enters the build. No unlicensed "free online" asset is permitted.

### 5.6 IP clearance and similarity review

- **Design-level originality check:** all character names, world names, book titles, story text, UI, art briefs and music briefs in this package are original to this project. No existing game, book, film or franchise characters, logos, music, art or story text are intentionally referenced. Common genre mechanics (merge-2, tile/order puzzle, cozy shop hub) are not claimed as exclusive.
- **Formal trademark and similarity search:** required before store asset/name lock (`OQ-007`); search "Bookstore Merge" and "The Library of Unwritten Worlds" in relevant classes/regions and check store titles for confusing similarity. If a conflict is found, rename via Decision Log and update all IDs/copy/art. This package does not claim the names are registered or clear.
- **Ownership:** commissioned artists/composers sign work-for-hire/assignment; AI-assisted outputs are reviewed, logged with tool/date/prompt ID and must meet the same originality and quality checks; no output is accepted unexamined.
- **No copied assets:** fonts are OFL; Unity packages are licensed; no third-party art, music or SFX are embedded in the design package.

### 5.7 Terms, support and incident handling

- **Terms/EULA:** short plain-language terms if required by store: personal, non-commercial licence to play; no online service; no accounts; no data collection; no warranties beyond platform law; refunds through platform. Legal counsel drafts/finalizes before launch.
- **Support:** a monitored support contact/URL is required before submission; FAQ covers install, save location, refund route, accessibility settings, language status, reporting a bug, and "we collect no data; please do not send personal information about a child." Do not ask users to email save files containing personal info; saves contain none, but support requests should stay minimal.
- **Security note:** no secrets or server keys in the client; no network calls; no PII in logs; logs are local and sanitized. Public store pages have no developer API keys.
- **Incident process:** (1) detect via store console, support or review; (2) contain by halting staged rollout or reverting to the previous approved build/store patch; (3) notify product owner and legal/privacy reviewer within 24 hours for any privacy, child-safety, purchase (N/A) or rating issue; (4) fix, test with regression and release audit; (5) document cause, impact, fix and prevention in `decision-log.md`; (6) respond to affected users through store/support without asking for unnecessary personal data.

## 6. Risk register and open items

- **Risks:** 15 active rows `RSK-001..RSK-015` in [`registers/risk-register.md`](registers/risk-register.md), covering core-loop disconnection, shallow weave, difficulty spikes, tutorial, eight-world art scope, low-end performance, reading load, hint mismatch, save corruption, accessibility gaps, content validity, schedule, store/trademark delays, narrative continuity and low-stakes perception.
- **Open questions:** 15 `OQ-001..OQ-015`; the release-critical ones are `OQ-001` (model/preset), `OQ-002` (platforms), `OQ-004` (playtest recruitment), `OQ-005` (Unity patch), `OQ-007` (trademark), `OQ-008` (art/audio sourcing), `OQ-011` (price).
- **Decisions:** 22 `DEC-001..DEC-022` in [`registers/decision-log.md`](registers/decision-log.md).

## 7. Release gates and sign-off

### 7.1 Release readiness checklist

| Gate item | Status | Evidence / note |
|---|---|---|
| All Deliverable Manifest items Written or N/A | PASS (design) | `deliverable-manifest.md`, `tools/validate_package.py` |
| Active modules satisfy acceptance criteria | PASS at design level | Module compliance notes; empirical items marked `HOLD` |
| Ethics Audit all PASS, 0 open FIX | PASS at design level | `ethics-audit.md`, 34 rows covering EQ-01..EQ-21 |
| Traceability covers all requirements and ID families | PASS (design) | `registers/traceability.csv`, generated and validated |
| Asset prompt coverage zero missing | PASS (plan) | `asset-engine.md`: 427 generated outputs, 9 source-only, 0 missing |
| No open P0/P1 defects | **HOLD — no build exists** | Defect tracker starts at M1 |
| Build, save/load, upgrade paths validated | **HOLD — verification pending** | `TC-SAV-001..007` at M2/M4 |
| Aspect ratios, inputs, devices tested | **HOLD — verification pending** | 5-resolution matrix + 3 device classes at M2/M4 |
| Accessibility and localization verified on devices | **HOLD — verification pending** | `TC-A11Y-*`, `TC-LOC-*` at M4 |
| Privacy, consent, ratings and policies reviewed | **HOLD — external review pending** | `POL-001..POL-014`; legal sign-off before launch |
| Performance/memory/30-minute soak pass | **HOLD — verification pending** | Budgets in `technical-plan.md` §5 at M2/M4 |
| Store assets and metadata ready | Plan complete; **HOLD — capture/production pending** | §3; real screenshots/trailer at M4/M6 |
| Prototype Gate 4 result | **HOLD — awaiting prototype test results** | `test-notes.md`; no test has run |
| Release readiness overall | **HOLD — verification pending** | No build, device test, store submission or legal sign-off exists yet |

### 7.2 Handoff sign-off (Design baseline, 2026-12-30)

| Role | Name / owner | Decision | Date | Exceptions with owner |
|---|---|---|---|---|
| Product owner | `OQ-001` owner (to be named) | Pending confirmation of Standard preset and premium model | 2026-12-30 | Premium/no-monetization and platform assumptions open until confirmed |
| Game design | Claude (design package author) | Design baseline delivered for review | 2026-12-30 | Prototype fun and timing unverified; `OQ-004` recruitment pending |
| Technical lead | To be named at project charter | Pending review | 2026-12-30 | Unity patch/package versions and device budgets unverified (`OQ-005`) |
| Art director | To be named at project charter | Pending review | 2026-12-30 | Assets are specified and prompted, not produced (`OQ-008`) |
| Audio designer | To be named at project charter | Pending review | 2026-12-30 | Audio is specified and prompted, not produced (`OQ-009`) |
| Accessibility/UX lead | To be named at project charter | Pending review | 2026-12-30 | Device/contrast/focus evidence pending |
| QA lead | To be named at project charter | Pending review | 2026-12-30 | No prototype/build test evidence yet |
| Producer | To be named at project charter | Pending review | 2026-12-30 | Budget/schedule are `ASM`; vendor quotes pending |
| Legal/privacy reviewer | To be named at project charter | Pending review | 2026-12-30 | Trademark, policy verification and privacy review pending (`OQ-006`, `OQ-007`) |

No signature is fabricated; all pending rows require a named human owner before build-start gate.

## 8. Acceptance criteria

- [x] Every platform policy item has a `POL` entry with source URL, date, owner and next review (14 rows).
- [x] Store assets, copy, preview video storyboard and screenshot plan are specified per platform.
- [x] Soft launch plan has a 2-4 week window, metrics (platform/voluntary, no in-game telemetry) and Proceed/Tune/Fix/Stop gates (`ASM`).
- [x] MVP scope, cut list, roles, milestones, budget assumptions and a risk register of 15 active rows exist.
- [x] Age rating, privacy policy outline, data inventory, consent N/A reason, children's rules and no-ads/no-IAP disclosure are specified.
- [x] Every third-party asset/package is in the licence register; generated/commissioned provenance is tracked.
- [x] Trademark/similarity status is honest: design-level originality done; formal search is `OQ-007`.
- [x] 90-day post-launch plan has patch rollback and change control; no live-ops kill switch is claimed where no server exists.
- [x] Legal/privacy sign-off owner role and date are recorded as pending, not fabricated.
- [x] Store copy avoids guaranteed retention, revenue or addiction claims and avoids fake urgency.
- [ ] Real legal review, trademark clearance, store policy verification at submission and final asset capture — **HOLD — external and build-dependent verification pending**.

## 9. Compliance note

This file implements `modules/release-and-legal.md` for the Standard preset: policy register summary, MVP/cut list, RACI roles, milestones, budget assumptions, store checklist, copy, video storyboard, screenshot plan, soft launch, 90-day plan, privacy/children review, licence register, IP clearance status, support/incident process, release gates and sign-off. All legal, policy, build and market items remain `HOLD` with named owners rather than fabricated approvals. No ad vendor, analytics vendor or IAP vendor is named because none is used.
