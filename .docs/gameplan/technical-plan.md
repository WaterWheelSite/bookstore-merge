# Unity Technical Plan

Owns the Unity baseline, architecture, save system, determinism statement, performance budgets, platform adaptation, build/release process and debug strip list. General engineering standards live in `references/unity-production-standards.md`; the project-specific data, rules and UI live in the corresponding design files. No Unity project or build exists yet; this is an implementation plan, not a claim that code or a build is present.

## 1. Technical baseline

| Item | Decision | Exact version or rule | Reason | Owner |
|---|---|---|---|---|
| Unity version | Unity 6 LTS | `6000.0.x` LTS; pin the exact verified patch at project bootstrap (`OQ-005`) | Stability, 2D tooling, platform support | Technical lead |
| Render pipeline | URP 2D Renderer | URP package version matching pinned editor; 2D Renderer, no 3D renderer features | Layered sprite dioramas and 2D lights at mobile cost | Technical lead |
| Scripting backend | IL2CPP, ARM64 | Android ARM64; iOS ARM64; Windows x64 | Store requirement and performance | Technical lead |
| Minimum OS / browser | Android 9+ (API 28), iOS 15+, Windows 10/11 x64 | Verify current store requirements (`POL-001`, `POL-006`); no web build at launch | Launch platform scope (`DEC-012`) | Technical lead |
| Input | Unity Input System | One action map with Touch, Keyboard/Mouse and Gamepad schemes; 1.11.x version pinned at bootstrap | Input parity and remapping path | Technical lead |
| UI text | TextMeshPro (UGUI) | TMP font assets for Fraunces and Atkinson Hyperlegible; dynamic size via settings | Crisp text, 150% reflow, localization | UI developer |
| 2D tools | SpriteRenderer, composite/trigger colliders, no Physics2D dynamics | Sorting layers per `screens-and-ui.md` §10; kinematic lane segments only | 2.5D layered look without physics determinism risk | Technical lead |
| Data format | JSON source of truth + ScriptableObject catalogs | `storybook-schema/1` JSON imported and validated at build; no runtime JSON parsing in hot path unless reading save | Designer/validator workflow and stable IDs | Technical lead |
| Testing | Unity Test Framework | EditMode for domain/progression/save; PlayMode for flows; 100 test cases in `test-notes.md` | Regression safety | QA lead |
| Localization | Unity Localization | Keyed string tables; English launch; pseudo-localization test | String keys, no baked UI text | UI developer |
| Version control | Git + Git LFS | LFS for PSD/KRA, WAV, PNG atlases and large binaries; `.meta` files committed | Team workflow and binary size | Producer |

**Third-party dependencies:** only Unity packages (URP 2D, Input System, Localization, Addressables, Test Framework, TextMeshPro) and two OFL fonts. No ads, analytics, crash-reporting, purchase, notification, social or network SDK is included. Package versions are pinned in `Packages/manifest.json` and recorded in the licence register at bootstrap.

## 2. Architecture and key systems

### 2.1 Assembly and layer boundaries

| Layer / assembly | Responsibility | Must not depend on |
|---|---|---|
| `BookstoreMerge.Domain` | Pure C# rules: Press merge/draw/shelve/bind/undo/jam, star formula, weave order check, Lamplight ledger, unlock rules, ending line validation | UnityEngine, UI, animation, audio, platform APIs |
| `BookstoreMerge.Application` | Use cases and orchestration: start book, apply press action, submit weave, restore room, collect note, choose ending, save triggers | MonoBehaviour scene objects |
| `BookstoreMerge.Content` | Stable-ID catalogs, ScriptableObjects generated from validated JSON, localization tables | Mutable runtime state |
| `BookstoreMerge.Infrastructure` | Atomic local save, JSON serializer, file paths, migration, local settings, optional platform adapter boundaries (none active) | Gameplay rules |
| `BookstoreMerge.Presentation` | MonoBehaviours for UI, Binding Press view, diorama stage, input intent, animation, audio, accessibility application | Direct mutation of domain internals |
| `BookstoreMerge.Tests` (Editor/PlayMode) | EditMode domain, save, solver, ledger tests; PlayMode flows and scene smoke | N/A |

Dependency direction is Presentation → Application → Domain; Infrastructure implements interfaces defined in Application/Domain; Content is read-only data. No global mutable singleton carries game state; one composition root in `Boot.unity` constructs services and injects them.

### 2.2 Key system table

| System ID | System | Responsibilities | Interface / events | Failure and offline behaviour | Test hooks |
|---|---|---|---|---|---|
| `SYS-INPUT-01` | Input router | Map touch/mouse/keyboard/gamepad/Focus to intent actions; debounce navigation; cancel drags on focus loss | `SelectLeaf`, `DrawLeaf`, `Merge`, `BindPage`, `Shelve`, `Undo`, `Reset`, `Hint`, `MoveTo`, `Interact`, `PlacePage`, `SubmitWeave`, `Pause`, `AdvanceDialogue` | No input device: keyboard/mouse fallback; focus loss cancels drag and pauses | Input adapter test double; TC-GP-004, TC-PLT-001, TC-A11Y-007 |
| `SYS-CONTENT-01` | Book catalog loader | Load and validate 8 books, 4 chapters, pages, gates, queues, localization keys | `IBookCatalog.Get(bookId)`, `ValidateAll()` | Invalid content fails build; missing localized key falls back to key text and logs locally, never crashes | Validator runs on build; TC-DAT-001..005 |
| `SYS-PRESS-01` | Binding Press domain | Deterministic state machine; Draw/Merge/Bind/Shelve/Undo/Reset; jam check; fold count; star result | `PressState`, `Apply(PressAction)`, `CanUndo`, `ComputeStars(par)` | No failure state can lose story progress; invalid action returns unchanged state | EditMode state-transition tests; TC-GP-001..010 |
| `SYS-HINT-01` | Hint solver | BFS/A* over `PressState` with Draw/Merge/Bind/Shelve minimizing folds; bounded 200,000 states; Weave hint from authored solution | `NextPressAction(state)`, `NextWeaveHint(gateId, placed)` | If no solution, returns `UndoRecommended`; if budget exceeded, returns a safe authored clue and suggests Undo; never throws to UI | Replay every hint in test; TC-GP-006, TC-DAT-002 |
| `SYS-WEAVE-01` | Story Weave validator | Compare ordered page IDs to gate solution; return solved/not-yet and first wrong frame index; consume pages only on solve | `Check(gateId, orderedPageIds)` | Stateless pure check; wrong order leaves pages intact | EditMode; TC-GP-011, TC-GP-012 |
| `SYS-WORLD-01` | Diorama controller | Load one world bundle; place four layers and overlays; move Noah along authored lane; manage hotspot range, gate mask, NPC pose, keepsake flag | `EnterWorld(worldId, gateMask)`, `SetGateSolved`, `SetRestored`, `MoveTo`, `Interact` | If Addressables world bundle fails to load, show `SCR-SYS-05` Retry and keep the press state saved; never lose progress | PlayMode smoke per world; TC-GP-013, TC-PRF-002 |
| `SYS-PROG-01` | Progression and ledger | First-clear Lamplight +3, Keepsake +1, room/trinket purchases, unlock conditions, best stars, ending choice | `GetSnapshot()`, `CompleteBook`, `CollectNote`, `BuyRoom`, `ChooseEnding` | Transactional in memory then atomic save; insufficient balance/owned item returns unchanged state | EditMode ledger plus 10,000-run simulator; TC-PRG-001..006 |
| `SYS-SAVE-01` | Save service | Versioned JSON save, atomic temp+replace, one `.bak`, load fallback, migration, debounced writes | `Load()`, `Save(snapshot)`, `SaveNow()`, `Recover()` | Main corrupt → load `.bak`; both corrupt → offer New Game with plain message; storage full → keep session in memory and show Retry/Continue Session | Fault-injection tests; TC-SAV-001..007 |
| `SYS-UI-01` | Screen stack and focus | Route screens/popups, Back order, focus trap/restore, rapid-tap debounce, toast queue | `Push(route)`, `Pop()`, `Replace(route)`, `ShowToast` | Unknown route returns to Hub and logs locally; missing focus target falls back to screen default; no raw errors | PlayMode navigation; TC-UI-001..010, TC-NAV-001..005 |
| `SYS-TUT-01` | Tutorial service | Step 001..012, one-idea triggers, skip, replay, persistence, soft nudge | `TryAdvance(event)`, `Skip()`, `Replay()` | If trigger state is missing, skips to next applicable step; never blocks pause; completes on skip | PlayMode; TC-TUT-001..005 |
| `SYS-ANIM-01` | Animation controller | Play procedural tweens and generated character sheets; bind `ANM-*` to committed domain state; enforce reduced-motion replacements, interrupt/end states and ambient pause | `Play(animId)`, `SetReducedMotion(bool)`, `PauseAmbient(bool)` | Missing clip logs locally and snaps to deterministic end pose; reduced motion selects the static alternative; ambient pauses on pause/popup/weave | Animation checklist recorder; TC-ANI-001..006, TC-A11Y-004 |
| `SYS-AUDIO-01` | Audio and haptics | Music/ambience/SFX playback, variant rotation, pitch ladder, ducking, quiet dips, focus handling, mixer groups, haptics | `PlaySfx(id, variant?)`, `PlayMusic(id)`, `Duck`, `Haptic(id)` | Missing clip logs locally and falls back to silent; audio focus loss mutes and pauses; haptics silently no-op if unsupported | Audio adapter recorder; TC-AUD-001..006 |
| `SYS-A11Y-01` | Accessibility applier | Apply text scale, reduced motion, high contrast, colourblind thread palette, captions, haptics | `Apply(settings)`, events `OnAccessibilityChanged` | Invalid saved setting falls back to default 100% / motion on / standard palette; never crashes | PlayMode matrix; TC-A11Y-001..010 |
| `SYS-LOC-01` | Localization | Key lookup, English table, pseudo-localization in dev builds, font fallback | `GetString(key, args)`, `SetLocale("en")` | Missing key returns `[key]` in dev, safe fallback in release and records local warning without PII | Key audit; TC-LOC-001..003 |
| `SYS-ERROR-01` | Error boundary | Catch unexpected exceptions at screen/system boundaries, sanitize message, show `SCR-SYS-05`, write local-only sanitized log | `Report(exception, context)`, `LastError` | Raw exception text/paths never shown to player; log stored locally, no network | Fault fixture; TC-REL-004 |
| `SYS-BUILD-01` | Build validator | Run content validator, asset audit, localization key audit and test suite before build; stamp build metadata | CLI `Tools/validate_all` | Any validator failure blocks build; no runtime effect | CI; TC-DAT-*, TC-REL-* |

**Explicitly absent services:** ads, IAP, analytics, consent, notifications, multiplayer/network, cloud save and social. There is no interface, SDK, permission or scene for them (`REQ-030`, `REQ-031`). No optional platform service can fail because none exists.

### 2.3 Data flow

1. Authored JSON `data/books.json` is validated in CI by `tools/verify_books.py`.
2. Unity import tool reads the JSON and writes read-only ScriptableObject catalogs plus a manifest hash; build fails on schema/hash mismatch.
3. `Boot.unity` loads catalogs, settings and save, validates save version and constructs services.
4. `Bindery.unity` loads the selected book catalog into `PressBoardView`; every action is sent as an intent to `PressDomain`; the committed state is rendered; `SaveService` writes after settled actions.
5. `World.unity` loads only the current world Addressables group, applies the saved gate mask and restores overlays; Story Weave calls `WeaveValidator`; final gate calls `ProgressionService.CompleteBook` once.
6. `Hub.unity` reads the save snapshot and shows shelf/rooms/Blank Book; the next scene unloads the previous world group and releases its atlas handles before loading another.

## 3. Save system

### 3.1 Save content and schema version

- **File:** `save.json` in the platform's private app-data directory; backup `save.bak`; temp `save.tmp` during write. No cloud, account or network.
- **Maximum size:** 64 KB (`ASM-022`); real expected size 2-6 KB. If serialized bytes exceed 64 KB, save is rejected with a local error and the previous save stays untouched.
- **Schema version:** `1`. Example structure:

```json
{
  "schema": "bookstore-merge-save/1",
  "version": 1,
  "created_with": "0.1.0",
  "profile": {
    "books": {
      "BOOK-01": {"state": "RESTORED", "best_stars": 3, "first_clear": true, "gate_mask": 7, "note_collected": true, "press": null}
    },
    "lamplight": 0,
    "rooms": {"RMS-01": true, "RMS-02": false, "RMS-03": false, "RMS-04": false, "RMS-05": false},
    "trinkets": {"TRK-01": false, "TRK-02": false, "TRK-03": false, "TRK-04": false},
    "ending_line": null,
    "beats_seen": ["STB-001"]
  },
  "settings": {"music": 80, "sfx": 90, "mute_all": false, "haptics": true, "reduced_motion": false, "high_contrast": false, "colourblind_threads": false, "captions": true, "text_scale": 100, "language": "en"},
  "tutorial": {"complete": false, "step": 1, "skipped": false},
  "meta": {"last_saved_utc": "2026-12-30T00:00:00Z", "play_seconds": 0}
}
```

- **Press state:** when a book is `IN_PRESS` or `PAGES_READY`, `press` stores the canonical atomic state: `tray` (counts by thread+tier), `stack` (remaining ordered leaf IDs), `card` (four bound booleans), `folds` (integer), `undo_stack` (optional, capped 64 actions for undo after relaunch) and `streak` (UI-only, reset on load). World state stores `gate_mask` and `note_collected`; dialogue seen flags use `beats_seen`.
- **Settings** are saved in the same file; there is no consent/purchase/notification state because none exists.
- **No clock-dependent state:** no timers, streaks, daily claims or offline earnings. `last_saved_utc` and `play_seconds` are informational only and never gate content.

### 3.2 When saved

- After every settled press action (debounced 250 ms, flushed on pause/background/scene change); after world gate solve, Keepsake claim, final result, room/trinket purchase, ending confirm, settings change (debounced 250 ms), tutorial step/skip, beat seen, and app pause/background/focus loss.
- **Atomic write:** serialize to `save.tmp` in the same directory → flush/fsync if supported → close → if `save.json` exists rename/copy it to `save.bak` → replace `save.json` with `save.tmp` → verify read-back hash. If any step fails, keep the old main and surface a local save error; never leave a half-written main.
- **Load order:** try `save.json`; validate schema/version/types/invariants; if invalid, try `save.bak`; if both invalid, start New Game only after telling the player plainly and offering Retry first.
- **Debounce and rapid saves:** one writer at a time, coalesce pending snapshots; a save requested during a write queues the latest snapshot; no concurrent file writes.

### 3.3 Migration and recovery

- **Version chain:** `v1` is the initial schema. Future `v2` must include a pure `MigrateV1ToV2(JsonObject)` and tests with real `v1` fixtures. Unknown newer version is refused with a plain message (no destructive overwrite); player can keep files for support.
- **Example future migration (planning only):** adding `rooms` tier levels changes `rooms: bool` to `{"owned": bool, "level": 1}`; `MigrateV1ToV2` sets `level=1` for true, 0 for false, then writes `version=2`.
- **Corruption recovery:** validate invariants: Lamplight 0-999; stars 0-3; completed books form a prefix of `BOOK-01..BOOK-08` (except post-game); gate_mask 0-7; no room owned without enough lifetime supply; ending only after Book 8. Invalid values are clamped or the backup is used. Single-player save tamper is not a competitive threat; it is handled gracefully without harming progress.
- **Offline/reinstall:** all content and saves are local. Uninstall removes local progress unless the platform's automatic device backup restores app data (Android auto-backup / iOS device backup if enabled); there is no developer-operated cloud restore. Support page explains this plainly.
- **Device clock:** no clock-dependent system; changing the clock forward/backward changes nothing.

### 3.4 Save tests

`TC-SAV-001..007`: fresh save/load round trip; kill mid-write leaves main or `.bak` valid; corrupt main falls back to `.bak`; storage-full/denied leaves old save and shows Retry; rapid saves/debounce; clock forward/back has no effect; version migration fixture from v1 (synthetic v2 test) and unsupported-version refusal; max-size/invariant clamping.

## 4. Determinism and repeatability

- **No physics-dependent outcomes.** Merge, bind, shelve, undo, jam detection, star formula, weave check, Lamplight ledger, unlocks and ending choice are pure integer/string finite-state rules with stable IDs. No `UnityEngine.Random`, `Time.deltaTime` or physics solver affects domain outcomes.
- **Walking:** kinematic movement on authored 1D lane segments; Noah's x position is presentation state and never changes puzzle/ledger outcomes. Story interactions are gated by distance ≤160 px and interaction intent, with deterministic nearest valid approach point.
- **Randomness:** none in gameplay. Presentation-only particles/audio variants use a seeded local visual random stream whose seed is logged in development builds for replay reproduction; it never affects state.
- **Test policy:** EditMode tests replay each canonical press plan 100 times and assert identical final state hash; weave checks and star boundaries are exhaustive; the 10,000-session ledger simulator runs in CI (`tools/simulate_economy.py`). No device tolerance is required because there is no physics. If future scope adds physics, this section must be revised with a tolerance plan and 100-run two-device test before use.

## 5. Performance budgets

All values are `ASM` starting budgets validated on real devices in the vertical slice. Target **60 FPS, never below 30 FPS**. 30-minute soak is mandatory before release.

| Metric | Low-end Android | Mid Android / iPhone | High Android | Windows desktop | Notes |
|---|---|---|---|---|---|
| Target FPS | 60 target, floor 30 | 60 target, floor 30 | 60 target, floor 30 | 60 target, floor 30 | VSync on; no frame pacing below 30 in any tested scene |
| Draw calls / batches | ≤ 120 | ≤ 150 | ≤ 180 | ≤ 200 | 4 world layers + actors + UI; atlases per world |
| Working memory | ≤ 350 MB | ≤ 500 MB | ≤ 700 MB | ≤ 800 MB | Includes Unity runtime; memory warning handled by dropping particles/foreground first |
| Active texture memory | ≤ 100 MB | ≤ 124 MB | ≤ 156 MB | ≤ 200 MB | Matches `art-assets.md` §4.2 |
| Audio memory | ≤ 40 MB | ≤ 48 MB | ≤ 56 MB | ≤ 64 MB | Streamed music, one world ambience, pooled SFX |
| Install / build size | ≤ 450 MB | ≤ 500 MB | ≤ 550 MB | ≤ 800 MB | Addressables packed per world; verify store limits (`POL-001/006/010`) |
| Cold start to Menu | ≤ 6 s | ≤ 5 s | ≤ 4 s | ≤ 4 s | After first launch shader warm-up; measure median of 10 |
| Book (world) load | ≤ 3 s | ≤ 2.5 s | ≤ 2 s | ≤ 2 s | From Enter Book tap to interactive, one world group |
| Restart / Rewind time | ≤ 1 s | ≤ 1 s | ≤ 1 s | ≤ 1 s | From Rewind/Reset tap to playable state |
| GC allocation per frame in gameplay | ≤ 1 KB | ≤ 1 KB | ≤ 1 KB | ≤ 1 KB | No per-frame LINQ/string concat in hot paths; pooled particles |
| 30-minute soak | No leak, FPS floor ≥ 30, memory stable ±10% after warm-up | Same | Same | Same | One book + hub loop; log memory, FPS, GC, handle count |

**Battery/heat check:** 20-minute play on a mid Android device; device temperature must not rise enough to trigger throttling below 30 FPS; reduce ambient particle rate first if needed. **Memory warnings:** release non-active world atlases/particle pools, then foreground parallax, then background particles; never drop UI or sound. **Windows:** test 1080p and 1440p windowed and fullscreen, alt-tab/focus loss, Steam overlay focus.

## 6. Platform adaptation and policy register

| Platform | Build format and size rule | Session expectation | Features trimmed | Input | Ad flow differences | Save / lifecycle notes |
|---|---|---|---|---|---|---|
| Android 9+ | AAB for Play, ARM64, IL2CPP; ≤ 450 MB install target; target current required API (`POL-001`) | 12-18 min landscape sessions | Low-end tier reduces particles/foreground parallax; no ads/IAP/notifications | Touch primary; gamepad supported; back button follows screen table | N/A — no ads | Private app data; atomic local save; auto-backup may restore if OS backs up; no internet permission |
| iOS 15+ | Xcode archive/IPA, ARM64, IL2CPP; ≤ 500 MB; build with current required SDK (`POL-006`) | 12-18 min landscape sessions | Same tiering; haptics native Taptic where available | Touch primary; gamepad supported; Home indicator safe area | N/A — no ads | Private app data; File Protection standard; device backup may restore app data; no tracking prompt because no tracking |
| Windows 10/11 (Steam) | x64 IL2CPP build via Steam depot; ≤ 800 MB; store assets per `POL-010` | 12-18 min, longer desktop sessions possible | Full quality, keyboard/mouse and gamepad | Mouse/keyboard + gamepad; Esc = Back/Pause; window focus loss pauses and mutes | N/A — no ads | `%USERPROFILE%/AppData/LocalLow/<company>/<product>/save.json`; no cloud sync; Steam overlay focus handled |

**Policy rows:** `POL-001..POL-014` in `registers/policy-register.md` cover target API/SDK, data safety/privacy labels, families, ratings, paid app pricing, Steam store assets/content survey and child privacy. "Verify current platform policy" applies at submission; no ad or IAP policy rows are needed because those features do not exist. **Offline/no-network:** Android manifest contains no `INTERNET` permission; iOS has no network entitlement usage; Windows build makes no socket calls. TC-PLT-005 verifies with network disabled and a traffic audit.

## 7. Build, CI, release and rollback

### 7.1 Versioning and builds

- **Version:** semantic `MAJOR.MINOR.PATCH` plus build number (`0.1.0+001` for prototype, `0.5.0` vertical slice, `0.9.0` beta/soft launch, `1.0.0` launch). Build metadata records git commit, content schema version, content hash, validator result and Unity version.
- **Configurations:** `Development` (debug menu, logs, dev cheats), `Release` (debug stripped, no cheat menu, no verbose logs). Scripting define `DEVELOPMENT_BUILD || UNITY_EDITOR` wraps every debug/cheat and content-inspector class; release build additionally runs a post-build symbol/asset scan for `TEMP-ASSET`, debug menu strings and cheat key bindings.
- **Signing:** Android keystore and iOS certificates stored in CI secret store, never in repo; Windows build unsigned for local test, Steam depot signed by platform pipeline; secrets never logged.
- **Artifacts:** `Builds/<platform>/<version>/<product>.<ext>` and SHA256 manifest; store uploads from CI artifact only.

### 7.2 Reproducible build steps

1. Checkout repo at tagged commit; restore Git LFS assets; install pinned Unity `6000.0.x` and package cache.
2. Run Python design validation: `python tools/verify_books.py`, `python tools/simulate_economy.py`, `python tools/validate_package.py` (design gate) and Unity content import validation.
3. Compile assemblies; run EditMode tests (domain, save, ledger, hint replay, content, localization key audit, asset audit).
4. Run PlayMode smoke (boot → menu → hub → book 1 press → world → result; save/load; settings; reduced motion; sound off).
5. Build `Development` and `Release` per platform with IL2CPP; fail on compile error, validator error, missing prompt/asset, or `TEMP-ASSET`.
6. Run release artifact checks: size, permissions/entitlements, debug menu stripped, no debug strings, no network symbols/SDKs, no `TEMP-ASSET`.
7. Upload artifact + checksum + test report; deploy to internal track / Steam beta / device lab.

CI pipeline stages (GitHub Actions or equivalent): `validate-content` → `editmode-tests` → `build-dev` → `playmode-tests` → `build-release` → `artifact-audit` → `deploy-internal`. Unity license and signing secrets are repository/environment secrets; no license file is committed. Nightly build runs the 30-minute soak on the low-end Android device farm once available.

### 7.3 Release, rollout and rollback

- **Release checklist:** all P0/P1 tests pass; zero open P0/P1 defects; save migration and corruption recovery pass; 5-resolution layout and 3-platform smoke; accessibility passes; ethics audit all PASS; traceability current; store assets/copy/ratings/privacy declarations ready; licence register complete; asset audit zero missing/`TEMP-ASSET`.
- **Staged rollout:** internal → closed beta (25-50 players) → soft-launch test markets (2-4 weeks) → worldwide. Because there is no server, "rollback" is a store patch: halt rollout in store console, revert to previous approved build binary, keep save schema backward-compatible (v1 remains readable) or ship a forward-fix that reads both. No remote kill switch or feature-flag service exists; content is bundled and versioned in the build.
- **Hotfix policy:** save-compatible patch `x.y.Z+1`; any save schema change needs a migration and a new DEC; never ship a save-breaking change without backup/restore tests.

## 8. Debug and cheat menu (QA only)

| Cheat / tool | Purpose | Access | Release strip proof |
|---|---|---|---|
| Unlock all books | Test chapters 3-4 and post-game quickly | Dev build, F1 debug overlay + build-specific code | Entire `DebugMenu` class and input map wrapped in `#if DEVELOPMENT_BUILD || UNITY_EDITOR`; release audit greps `Cheat_` symbols and debug overlay prefab GUID; TC-REL-004 checks no debug overlay opens |
| Grant 99 Lamplight | Test room affordability and purchase caps | Dev overlay | Same wrapper; release build has no code path and audit verifies ledger constant |
| Skip current weave | Test gate transitions | Dev overlay | Same wrapper |
| Jump to book/gate | Test any world layer/hotspot | Dev overlay | Same wrapper |
| Reveal solver / state hash | Verify hint and deterministic state | Dev overlay + local console | Same wrapper; no solver debug UI in release |
| Force save error / corrupt main | Test `SCR-SYS-05` recovery | Dev overlay only | Same wrapper |
| Low-end tier toggle | Test reduced particles/foreground | Dev overlay | Same wrapper; production tier is device-driven only |
| FPS/memory overlay | Profile | Dev overlay | Stripped in release |

Debug menu never writes hidden flags into the save except the specific state under test, uses a separate `qa_` prefix in dev settings, and is listed in the release artifact audit. `TC-REL-004` runs a release build and verifies debug key, overlay prefab, cheat strings and `TEMP-ASSET` are absent.

## 9. Coding standards and hygiene

- **Style:** C# nullable enabled, file-scoped namespaces, one public type per file, `PascalCase` types/methods, `_camelCase` private fields, no magic numbers in gameplay rules (constants in domain/config), no `FindObjectOfType` in hot paths, explicit subscriptions/unsubscriptions, no `DontDestroyOnLoad` global state besides the composition root.
- **Domain purity:** `BookstoreMerge.Domain` references no UnityEngine types; rules accept plain structs/records and return results/events. Presentation adapts state; it never computes stars, Lamplight, unlock or jam logic.
- **Logging:** development logs include state IDs and build version; release logs only sanitized error codes; no personal data, file paths or save contents in logs. No PII exists in the product.
- **Content hygiene:** stable IDs; display names never used as keys; all UI strings via localization keys; generated catalogs read-only; JSON schema validated before import.
- **Git:** short-lived branches, conventional commit intent, pull-request review for domain/UI/save changes, `.meta` and LFS tracked, no secrets, no `Library/`/`Temp/`/`Builds/` committed; architecture decisions recorded in `decision-log.md`.
- **Review rules:** domain changes need EditMode tests; save changes need corruption/migration tests; UI changes need 5-resolution and 150% text check; new asset needs acceptance check and prompt coverage; any scope change updates requirements, registers and traceability.

## 10. Technical acceptance criteria

- [x] Unity version policy, render pipeline, packages, scripting backend, min OS and reproducible build steps are recorded; exact patch pinned at bootstrap (`OQ-005`).
- [x] Every active system has responsibility, interface, failure/offline behaviour and test hook; no obsolete ad/IAP/analytics/consent/notification systems exist.
- [x] Core gameplay is independent of presentation and platform; no optional service affects play.
- [x] Save is atomic with `.bak`, schema version, migration plan, corruption recovery and clock-change N/A statement.
- [x] Determinism is pure finite-state with a 100-replay test and 10,000-run ledger simulator; physics determinism is explicitly `N/A — no physics-dependent outcome`.
- [x] Performance budgets include 60 FPS target / 30 FPS floor, memory, active texture, audio, sizes, start/load/restart times, GC and 30-minute soak.
- [x] Platform adaptation covers Android, iOS and Windows; policy entries exist.
- [x] Debug/cheat menu lists every cheat, access gate and release strip proof.
- [x] No multiplayer/network is designed or requested; game is offline-only.
- [ ] Budgets are measured on physical devices and the 30-minute soak passes — **HOLD — verification pending**; no build or measurement exists yet.

## 11. Compliance note

This file implements `modules/unity-engineering.md` for the Standard preset: baseline, layers, key systems with failure and test hooks, save schema/recovery, determinism, budgets, platform adaptation, build/CI/release/rollback, debug strip and standards. Values are `ASM` starting budgets and are not claimed as measured. No vendor ad, IAP, analytics or notification SDK is named because none is used. The unchecked hardware performance items are recorded as `HOLD — verification pending`.
