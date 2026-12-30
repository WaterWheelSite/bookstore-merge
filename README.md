# Bookstore Merge — The Library of Unwritten Worlds

A cozy 2.5D story-puzzle adventure about mending unfinished books at your grandmother's magical bindery, then stepping through each completed book into its miniature world to weave the missing pages back into place.

> "Some books tell stories. Some books create worlds. And one unfinished book is waiting for you to write its ending."

## Repository contents

This repository holds the complete **Standard-preset game design and implementation plan** under [`.docs/gameplan/`](.docs/gameplan/). It is a design package, not a Unity project or playable build.

- **Start here:** [`.docs/gameplan/GAME-DESIGN.md`](.docs/gameplan/GAME-DESIGN.md) — master document with every design area, register snapshots, traceability summary and final self-check.
- **Progress and next actions:** [`.docs/gameplan/PROGRESS.md`](.docs/gameplan/PROGRESS.md)
- **Deliverable manifest:** [`.docs/gameplan/deliverable-manifest.md`](.docs/gameplan/deliverable-manifest.md)
- **Asset prompt pack:** [`.docs/gameplan/asset-engine.md`](.docs/gameplan/asset-engine.md) — **427 generated-output prompts** (248 visual outputs, 25 character sheets, 132 SFX variants, 22 music tracks/stems) plus 9 source-only items; coverage **PASS, zero missing prompts**.

### Design package map

| Area | File |
|---|---|
| Game profile, hypothesis, classification | [`profile.md`](.docs/gameplan/profile.md) |
| Module activation (18 active, 5 N/A, 0 blocked) | [`module-activation.md`](.docs/gameplan/module-activation.md) |
| Core loop, controls, rules, objects, tutorial, hints, recovery | [`mechanics.md`](.docs/gameplan/mechanics.md) |
| 8 book-worlds, difficulty curve, data format, full samples | [`levels.md`](.docs/gameplan/levels.md) |
| Cast, 28 story beats, four mystery boxes, three endings | [`narrative.md`](.docs/gameplan/narrative.md) |
| Lamplight ledger, 5 rooms, 4 trinkets, unlock schedule, simulator | [`economy.md`](.docs/gameplan/economy.md) |
| Six-step colour combo and 25 reward/comfort rows | [`reward-map.md`](.docs/gameplan/reward-map.md) |
| 21 screens, UI tokens, components, prefab plan | [`screens-and-ui.md`](.docs/gameplan/screens-and-ui.md) |
| Art direction, 2.5D look system, 206-asset register, budgets | [`art-assets.md`](.docs/gameplan/art-assets.md) |
| 159 animations, 53 SFX bases / 132 variants, 22 music tracks, 6 haptics | [`animation-audio.md`](.docs/gameplan/animation-audio.md) |
| Unity 6 LTS baseline, 16 systems, save, performance, CI, debug strip | [`technical-plan.md`](.docs/gameplan/technical-plan.md) |
| Measurable accessibility, English launch, fonts, expansion | [`accessibility-localization.md`](.docs/gameplan/accessibility-localization.md) |
| Full ethics audit (`EQ-01..EQ-21`, 34 PASS, 0 open FIX) | [`ethics-audit.md`](.docs/gameplan/ethics-audit.md) |
| 100 test cases, playtest protocol, Gate 4/6 outcomes | [`test-notes.md`](.docs/gameplan/test-notes.md) |
| Store, policy, privacy, licences, production, 90-day plan | [`release-legal.md`](.docs/gameplan/release-legal.md) |
| Reuse audit (25 rows) | [`reuse-register.csv`](.docs/gameplan/reuse-register.csv) |
| Registers and 870-row traceability | [`registers/`](.docs/gameplan/registers/) |
| Machine-readable book recipes | [`data/books.json`](.docs/gameplan/data/books.json) |
| Machine-readable asset register | [`data/asset-register.csv`](.docs/gameplan/data/asset-register.csv) |

## At a glance

- **Genre / view:** 2.5D side-view story puzzle adventure; 2D layered diorama with 3D-looking rendered sprites and soft papercraft depth.
- **Core loop:** merge matching loose leaves into four Story Pages → bind them to open a book → step into its 2.5D world → place those pages in the right order at three Story Weaves → restore the world → earn stars and Lamplight → restore the bookshop and unlock the next book.
- **Scope:** 4 chapters × 2 books = **8 book-worlds**; 32 Story Pages, 24 Story Weave gates, 108 starting fragments, 28 story beats, 12 characters, 21 screens, 5 shop rooms, 4 trinkets, 8 Keepsake Notes.
- **Core rule:** two leaves merge only when Story Thread and tier match; a book opens only when its four required pages are bound; a Story Weave heals only when each gap receives the right page in the authored order.
- **No-fail design:** Press Jam and wrong weaves are reversible with free, unlimited hints/undo/rewind. Stars are mastery feedback only and never gate content.
- **Story:** Noah inherits Grandma Mara's bookshop, discovers she was the Last Storykeeper, meets rescued characters and the courteous former Last Editor Mr. Fenwick Quill, and learns that the blank book is his own story — its ending unwritten.
- **Assets:** 206 base visual assets (UI 60, hub 11, world 40, characters 12, objects/VFX 73, store 10), 25 character sheets, 159 animations, 53 SFX bases / 132 variants, 22 music tracks/stems, 6 haptics; **427 generated prompts** + 9 source-only items.
- **Platform / model (assumption):** Android 9+ and iOS 15+ landscape plus Windows 10/11 via Steam; touch, mouse/keyboard, gamepad; premium one-time purchase; no ads, IAP, subscriptions, live ops, notifications or runtime telemetry; English launch.
- **Accessibility:** WCAG 2.2 AA targets, 4.5:1 text / 3:1 essential UI contrast, colourblind-safe thread glyphs and tier notches, reduced motion, full sound-off play, 150% text, keyboard/gamepad-only play, 48 dp touch targets, captions, high-contrast mode and independent haptics toggle.

## Status

- **Design package:** complete at design level (Gates 1, 2, 3 and 5).
- **Prototype result:** `HOLD — awaiting prototype test results` (no prototype build or playtest has been run).
- **Release readiness:** `HOLD — verification pending` (no build, device test, legal/trademark review or store submission yet).
- **Business model / platforms:** assumptions to confirm (`OQ-001`, `OQ-002`, `OQ-003`, `OQ-011`).
- **Repository:** published under the `WaterWheelSite` GitHub organization, the accessible portfolio organization. The separate public `waterwheel` organization exists but the authenticated account has no membership there (`DEC-022`).
- **Next steps:** confirm assumptions in [`registers/assumptions.md`](.docs/gameplan/registers/assumptions.md), resolve open questions at their milestones, bootstrap Unity, run the Book 1 greybox prototype and five-player Gate 4 playtest, then build the vertical slice.

## Validate and regenerate the package

Requires Python 3.10+ (standard library only). From the repository root:

```powershell
python tools/verify_books.py
python tools/simulate_economy.py
python tools/build_assets.py
python tools/build_levels_doc.py
python tools/build_test_notes.py
python tools/build_traceability.py
python tools/build_registers.py
python tools/build_master.py
python tools/validate_package.py
```

- `verify_books.py` validates `data/books.json` and solves every Binding Press recipe (PASS 8/8; par 6/6/6/6/8/6/8/10).
- `simulate_economy.py` runs 10,000 randomized Lamplight ledgers (PASS; zero negative balances, soft locks or duplicate grants).
- `build_assets.py` regenerates the asset register, `data/spec.json`, `animation-audio.md` and `asset-engine.md` from `tools/spec_data.py`.
- `build_master.py` rebuilds `GAME-DESIGN.md` and `PROGRESS.md` from owner files and registers.
- `validate_package.py` checks required files, N/A files absent, register counts, ID families, 8 books/32 pages/24 gates, 21 screens, 100 test cases, 206 assets, 159 animations, 53 SFX bases/132 variants, 22 music tracks, 427 prompt outputs, 9 source-only rows, traceability references, no-placeholder rules and cross-document counts.

## Ownership and licence

All original design text, characters, worlds and generated-asset briefs are project-owned. Fonts are SIL Open Font License 1.1 (Fraunces, Atkinson Hyperlegible); Unity packages follow the Unity Companion License. No third-party art, music, ad SDK, analytics SDK or purchase SDK is used. See [`release-legal.md`](.docs/gameplan/release-legal.md) for the full licence register and pending legal/IP checks.
