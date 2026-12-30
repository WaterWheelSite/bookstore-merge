# Module Activation Report

- **Preset:** Standard (`ASM-001`)
- **Classification summary:** 2.5D story-driven puzzle adventure; book-world level sessions in a persistent bookshop hub; 4 chapters × 2 authored books; premium offline mobile landscape + Windows desktop.
- **Experience Hypothesis:** "For story-loving puzzle players aged 8-14 and cozy adventure players, this game delivers the feeling of being a Storykeeper who crafts real pages and watches them bring miniature worlds back to life, through the two-stage merge-and-weave mechanic, and succeeds if at least 4 of 5 target players can explain how a merged page changes a world, want to restore the next book, and rate enjoyment at least 4/5 in the prototype test within one 15-minute session."
- **Active module count / N/A count / blocked count:** 18 / 5 / 0.

Status definitions: `ACTIVE`, `OPTIONAL`, `NOT APPLICABLE`, `BLOCKED`.

| Module | Status | Reason | Inputs / dependencies | Deliverables | Validation |
|---|---|---|---|---|---|
| Game understanding and profile | ACTIVE | Core: defines the promise and falsifiable hypothesis | User brief | `profile.md` | Gate 1 review |
| Mechanics and interaction | ACTIVE | Core: merge-craft, Story Weave, exploration, hints, recovery | `profile.md`, game-feel reference | `mechanics.md` | TC-GP, TC-TUT |
| UI and screens | ACTIVE | Core: 21 screens, full flow, design system | Mechanics, art, animation | `screens-and-ui.md` | TC-UI, TC-NAV |
| Player experience | ACTIVE | Core always-loaded lens | `profile.md` | Psych Rationale tables in profile/mechanics | Design review |
| Prototype and validation | ACTIVE | Core gate process | `profile.md` | Prototype section in `test-notes.md` | Gate 4 protocol |
| Reuse audit | ACTIVE | Core: inspect portfolio before new work | Workspace and skill templates | `reuse-register.csv` | Gate 2 review |
| Technical architecture | ACTIVE | Unity project must be planned | Mechanics, save, performance | `technical-plan.md` | TC-SAV, TC-PRF, TC-PLT |
| Art and asset pipeline | ACTIVE | 2.5D worlds and 200 visual base assets require a pipeline | Art direction, UI | `art-assets.md`, `data/asset-register.csv` | TC-ART |
| QA and playtesting | ACTIVE | Standard preset requires test cases and playtest protocol | All modules | `test-notes.md` | 100 test cases, Gate 4/6 |
| Accessibility and localization | ACTIVE | Standard requires measurable rules and launch-language plan | UI, audio, animation | `accessibility-localization.md` | TC-A11Y, TC-LOC |
| Ethics | ACTIVE | Full audit required for Standard | All player-facing features | `ethics-audit.md` | ETH-001..ETH-034 all PASS |
| Game feel and reward | ACTIVE | Feedback, colour combo and reward map required | Game-feel reference | `reward-map.md` | TC-ANI, TC-AUD |
| Level and content design | ACTIVE | Eight authored book-worlds with deterministic recipes | Mechanics, narrative | `levels.md`, `data/books.json` | `tools/verify_books.py` |
| Narrative and world | ACTIVE | Character-led story with 28 beats and final choice | Worlds, cast | `narrative.md` | TC-DAT, TC-ETH-003 |
| Progression and economy | ACTIVE | Unlock schedule, Lamplight and shop restorations | Hub, levels | `economy.md` | TC-PRG |
| Simulation and systems | NOT APPLICABLE | No real-time, agent, physics or systemic simulation; merge and weave are deterministic finite-state rules owned by `mechanics.md` | N/A | No `simulation.md` | Marked N/A in manifest |
| AI and procedural systems | NOT APPLICABLE | All recipes, worlds, hints and dialogue are authored or solved deterministically; no runtime generation, adaptation or NPC AI | N/A | No `ai-procedural.md` | Marked N/A in manifest |
| Animation and audio | ACTIVE | Motion, sound, music and haptics communicate every state and payoff | Art, game feel | `animation-audio.md` | TC-ANI, TC-AUD |
| Monetization and live ops | NOT APPLICABLE | Premium one-time purchase; no ads, IAP, subscriptions, events or live operations. Free-completion risk is absent because there is no paid path (`DEC-008`) | N/A | No `monetization.md` | Marked N/A in manifest |
| Retention | NOT APPLICABLE | No daily rewards, streaks, notifications, timers or events; return visits come from unfinished books and optional collection only (`DEC-017`) | N/A | No `retention.md` | Marked N/A in manifest |
| Analytics and privacy | NOT APPLICABLE | No in-game telemetry, accounts, third-party SDKs or consent flows. Playtest notes are local and de-identified; privacy obligations live in `release-legal.md` | N/A | No `analytics-privacy.md` | Marked N/A in manifest |
| Release and legal | ACTIVE | Standard requires store checklist, policy register, privacy, licences and production plan | All modules | `release-legal.md` | TC-REL, TC-PLT |
| Asset prompts | ACTIVE | Mandatory for every preset: one prompt per generated output | Asset register, animation, audio, store | `asset-engine.md` | Coverage audit zero missing |

## Notes

- Every conditional module has a status and a reason; no module is silently omitted.
- Multiplayer, networking and social competition were not requested. No network module is designed; the game is offline-only and has no networking requirements.
- All `NOT APPLICABLE` reasons are copied to `deliverable-manifest.md` and `GAME-DESIGN.md`.
- Blocked count is zero. Prototype and release evidence are `HOLD`, which is a gate status, not a blocked module.
