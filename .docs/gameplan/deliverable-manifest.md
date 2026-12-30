# Deliverable Manifest

Preset: **Standard** (`ASM-001`). Output root: `C:\Work\Game-dev\bookstore-merge\.docs\gameplan\`. Every item is `Written` or `N/A — reason`; no empty placeholders exist.

| ID | File | Purpose | Module | Status | Preset required | Owner | Dependencies | Acceptance criteria |
|---|---|---|---|---|---|---|---|---|
| `DEL-001` | `GAME-DESIGN.md` | Complete master document rebuilt from all sections, registers and self-check | SKILL | Written | All | Design lead | All files | Complete at each step; counts match registers |
| `DEL-002` | `PROGRESS.md` | Gate/batch checklist, next action, open counts, output path | SKILL | Written | All | Design lead | All files | Current; gates honestly recorded |
| `DEL-003` | `profile.md` | Game Profile, classification, Experience Hypothesis, risks, smallest prototype | SKILL | Written | All | Game designer | User brief, skill refs | Gate 1 passes |
| `DEL-004` | `module-activation.md` | Module Activation Report with every module status and reason | SKILL | Written | All | Design lead | Profile, routing reference | Every module has status + reason; 18 active / 5 N/A / 0 blocked |
| `DEL-005` | `reuse-register.csv` | Reuse audit (25 candidates) | Reuse reference | Written | All | Technical lead | Workspace inspection | Gate 2 passes; every NEW explains reuse failure |
| `DEL-006` | `mechanics.md` | Core loop, controls, rules, state model, objects, tutorial, hints, recovery, mechanics | Mechanics | Written | All | Game designer | Profile, game-feel reference | Mechanics criteria pass; all edge cases and Psych Rationale |
| `DEL-007` | `reward-map.md` | Six-step colour combo and 25 reward/comfort rows `DM-001..DM-025` | Game feel | Written | All | Game designer / art director | Game-feel reference, animation/audio IDs | Every row complete; no payment/chance; reduced motion |
| `DEL-008` | `ethics-audit.md` | Full ethics audit `ETH-001..ETH-034` over `EQ-01..EQ-21` | Ethics | Written | All | Design lead / legal reviewer | All player-facing design | 34 PASS, 0 open FIX; full question coverage |
| `DEL-009` | `test-notes.md` | 100 test cases, playtest protocol, simulators, smoke list, Gate 4/6 outcomes | QA | Written | All | QA lead | Requirements, design package | 100 cases; 100% requirement coverage; HOLD recorded honestly |
| `DEL-010` | `screens-and-ui.md` | 21-screen flow, per-screen spec, UI tokens, components, icons, scene/prefab plan | UI | Written | Standard/Full | UI/UX lead | Mechanics, art, animation | UI criteria pass; all screens specified |
| `DEL-011` | `levels.md` | 8 full book-worlds, difficulty curve, data format, pipeline | Level design | Written | Standard/Full (5-10 samples) | Level designer | `data/books.json`, solver | 8 full samples; validator PASS; sawtooth/relief present |
| `DEL-012` | `narrative.md` | Premise, cast, 28 beats, delivery table, mystery boxes, endings, continuity | Narrative | Written | Standard/Full if active | Narrative designer | Profile, worlds, cast | Every beat skippable (except authored choice), max two lines; mystery boxes paid off |
| `DEL-013` | `economy.md` | Currencies, sources/sinks, balance, unlocks, rooms, integrity, 10,000-run simulator | Progression/economy | Written | Standard/Full if active | Economy designer | Levels, hub, tests | Balance through launch; no soft lock; simulator PASS |
| `DEL-014` | `simulation.md` | N/A — no real-time, agent, physics or systemic simulation exists; deterministic merge/weave rules are owned by `mechanics.md` | Simulation | N/A — reason | Only if systemic simulation active | — | — | Correctly absent; recorded here and in `GAME-DESIGN.md` |
| `DEL-015` | `ai-procedural.md` | N/A — all recipes, worlds, hints and dialogue are authored or solved deterministically; no runtime generation, adaptation or NPC AI exists | AI/procedural | N/A — reason | Only if AI/procedural active | — | — | Correctly absent; recorded here and in `GAME-DESIGN.md` |
| `DEL-016` | `art-assets.md` | Art direction, 2.5D look system, asset contract, inventory, budgets, workflow | Art | Written | Standard/Full | Art director | UI, asset register, prompts | Art criteria pass; 206 base assets specified |
| `DEL-017` | `animation-audio.md` | 159 animation rows, 53 SFX bases, 22 music tracks, 6 haptics, mixing/sound-off | Animation/audio | Written | Standard/Full if active | Animation/audio lead | Game feel, reward map, spec data | Animation/audio criteria pass |
| `DEL-018` | `monetization.md` | N/A — premium one-time purchase; no ads, IAP, subscriptions, events or live operations (`DEC-008`, `DEC-017`) | Monetization/live ops | N/A — reason | Only if ads/IAP/live ops active | — | — | Correctly absent; no vendor named |
| `DEL-019` | `retention.md` | N/A — no daily rewards, streaks, notifications, timers or events; return visits come from unfinished books and optional collection only (`DEC-017`) | Retention | N/A — reason | Only if return systems active | — | — | Correctly absent; recorded here and in `GAME-DESIGN.md` |
| `DEL-020` | `technical-plan.md` | Unity 6 LTS baseline, architecture, 16 systems, save, determinism, budgets, platforms, CI, debug strip | Unity engineering | Written | Standard/Full | Technical lead | Mechanics, save, UI, art | Technical criteria pass; build items HOLD |
| `DEL-021` | `accessibility-localization.md` | Measurable accessibility rules, launch language English, fonts, expansion, workflow | Accessibility/localization | Written | Standard/Full | Accessibility lead | UI, animation, audio | All accessibility rows have tests; launch language/RTL plan explicit |
| `DEL-022` | `analytics-privacy.md` | N/A — no runtime telemetry, accounts, third-party SDKs or consent flows; privacy/data inventory lives in `release-legal.md` §5.2 | Analytics/privacy | N/A — reason | Standard/Full if telemetry active | — | — | Correctly absent; privacy still covered in release/legal |
| `DEL-023` | `release-legal.md` | Policy summary, production plan, store assets/copy/video/screenshots, soft launch, 90-day plan, privacy, licences, IP, sign-off | Release/legal | Written | Standard/Full | Release manager / legal | All modules, policy register | Release criteria pass at design level; external checks HOLD |
| `DEL-024` | `asset-engine.md` | Final asset prompt pack: 427 generated outputs + 9 source-only items, coverage audit | Asset prompts | Written | All (mandatory) | Art director / producer | Asset register, animation, audio, store | Coverage PASS — zero missing prompts; zero prompt failures |
| `DEL-025` | `registers/requirements.md` | 32 atomic requirements `REQ-001..REQ-032` | Registers | Written | Per preset | Design lead | All modules, tests | Every REQ has priority, criterion, verification, test IDs |
| `DEL-026` | `registers/id-registry.md` | Registry of all ID families and entities | Registers | Written | Per preset | Design lead | All data files | Every ID family has owner, count and status |
| `DEL-027` | `registers/assumptions.md` | 22 assumptions `ASM-001..ASM-022` | Registers | Written | Per preset | Design lead | Profile, levels, economy | Every ASM has why, impact, validation plan, status |
| `DEL-028` | `registers/decision-log.md` | 22 decisions `DEC-001..DEC-022` | Registers | Written | Per preset | Design lead | Profile, design | Every DEC has date, alternatives, evidence, conflict, owner |
| `DEL-029` | `registers/open-questions.md` | 15 open questions `OQ-001..OQ-015` | Registers | Written | Per preset | Design lead | Design, release | Every OQ has why, options, owner, needed-by, status |
| `DEL-030` | `registers/risk-register.md` | 15 active risks `RSK-001..RSK-015` | Registers | Written | Standard/Full (≥10) | Producer | Production plan | Likelihood/impact/early warning/mitigation/owner |
| `DEL-031` | `registers/policy-register.md` | 14 platform policy rows `POL-001..POL-014` | Registers | Written | Per preset | Release manager | Store policy pages | Real URLs, check date, conservative value, owner, next review |
| `DEL-032` | `registers/traceability.csv` | 870 traceability rows covering every requirement, test and entity family | Registers | Written | Standard/Full | Design lead | All data, tests, IDs | Every requirement test/entity link resolves; generated by tool |
| `DEL-033` | `data/books.json` | Canonical `storybook-schema/1` content data | Content data | Written | Additional (level module) | Level designer | — | Validator PASS 8/8 books, 32 pages, 24 gates |
| `DEL-034` | `data/asset-register.csv` | 206-row asset contract register | Content data | Written | Additional (art module) | Art director | `tools/spec_data.py` | All contract fields complete; no empty field |
| `DEL-035` | `data/spec.json` | Machine-readable counts and ID lists for spec coverage | Content data | Written | Additional (validation) | Technical lead | `tools/spec_data.py` | Counts match generated docs and prompt pack |
| `DEL-036` | `tools/*.py`, `tools/spec_data.py` | Reproducible validators, content/asset/test/traceability builders, economy simulator | Tooling | Written | Additional (project) | Technical lead | Python 3.10+ stdlib | All commands PASS and are documented in README |
| `DEL-037` | `README.md`, `GAME-DESIGN.md`, `PROGRESS.md` | Repository entry point, master doc and progress | SKILL / project | Written | Additional | Design lead | All files | Repo entry is readable and accurate |

## Rules check

- Every deliverable is `Written` or `N/A — reason`; no omitted file is left blank.
- No file is created for an inactive module: `simulation.md`, `ai-procedural.md`, `monetization.md`, `retention.md` and `analytics-privacy.md` are absent and recorded N/A.
- Additional files referenced by active modules are listed: `data/books.json`, `data/asset-register.csv`, `data/spec.json`, the `tools/` validators/builders, and `README.md`.
- `asset-engine.md` is present for the Standard preset and passes its internal coverage audit (`427` generated outputs, `9` source-only, `0` missing, `0` prompt failures).
