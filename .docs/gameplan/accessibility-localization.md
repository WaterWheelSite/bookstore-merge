# Accessibility and Localization

Owns measurable accessibility and localization rules. Colour tokens, typography and layout live in `screens-and-ui.md`; 2.5D look tokens in `art-assets.md`; animation and audio alternatives in `animation-audio.md`. Baseline: **WCAG 2.2 AA** for UI plus mobile platform accessibility guidance. Every row below has a measurable check and a linked test case.

## 1. Accessibility requirements

| Area | Requirement | Measurement / acceptance | Test IDs |
|---|---|---|---|
| Colour and contrast | Normal text at least **4.5:1**; large text (≥24 px bold or ≥32 px regular) and essential UI at least **3:1**; colour is never the only signal. | Contrast script checks every token pair in `screens-and-ui.md` §5: lowest body pair 5.03:1, lowest button pair 5.36:1, focus ring 5.22:1 minimum; no state changes by colour alone. | `TC-A11Y-001` |
| Colourblind modes | Colourblind-safe thread palette toggle plus **always-on** thread glyph, name and tier notches; pattern backup on fills/bar/stars. | Protanopia, deuteranopia and tritanopia simulations on all 8 books: every leaf, Card slot, Weave frame and state still identifiable by glyph, notch, pattern, icon or text. | `TC-A11Y-002`, `TC-A11Y-003` |
| Sound-off play | Whole game completable with sound off; every critical audio cue has a visual, text or haptic substitute. | Full 8-book sound-off playthrough with Music/SFX at 0: all clues, feedback, state changes, rewards and hints readable; no step requires hearing. | `TC-A11Y-006`, `TC-AUD-006` |
| Reduced motion | Settings toggle removes screen shake, flash, zoom, rapid motion, tilt/travel, parallax and ambient drift; replaces with static outline/card/text/sound. | Compare every `ANM-*` row with mode on: no shake/zoom/parallax/ambient drift/confetti travel; all 159 rows have an implemented alternative. | `TC-A11Y-004`, `TC-ANI-006` |
| Text size | Settings option **150%** of body size without clipping or losing actions; 100% / 125% / 150%. | Layout test at 100% and 150% on 5 resolutions; every action remains reachable; body 26 px → 39 px at reference. | `TC-A11Y-008`, `TC-UI-009` |
| Screen reader and semantics | Every interactive element has a label, role and current value; state changes announced once; portrait/speaker labelled. | Screen-reader pass over Menu, Hub, Bindery, World, Story Weave, Result, Settings, Collection and Confirm. Each leaf announces thread, tier and match state; popups trap focus and restore it. | `TC-A11Y-009` |
| Keyboard and gamepad navigation | Complete play and navigation with keyboard and gamepad, visible focus, logical order, no focus trap; no pointer-only action. | Full Menu → 8-book completion path by keyboard only and by gamepad only; 17 controls in `mechanics.md` §2 have equivalents; focus ring #1D5FA8 + cream companion line. | `TC-A11Y-007`, `TC-GP-004`, `TC-PLT-001` |
| Touch targets and one-hand play | Minimum **48×48 dp** targets; spacing ≥16 px; primary actions reachable one-handed in landscape. | Measure every interactive bound; 96×96 px logical at 2x/1080p; primary Draw/Bind Story/Continue/Interact in lower 40% on phones; recorded on 3 device classes. | `TC-A11Y-010`, `TC-UI-005` |
| Haptics toggle | Independent on/off; haptics never the only feedback; defaults on only where supported. | Toggle test on iOS/Android/gamepad; every `HAP-001..006` has visible/text feedback; unsupported device shows disabled note and no error. | `TC-AUD-005` |
| High contrast | Optional mode strengthens outlines to 6 px, removes texture noise, darkens secondary text and increases state contrast. | Visual check in low-light and bright-light; contrast re-script passes; every state still distinguishable by shape/icon. | `TC-A11Y-001`, `TC-A11Y-003` |
| Photosensitivity | No more than **3 flashes per second**; no full-screen white flash; local glow < 25% of screen; respect platform/WCAG guidance. | Frame-by-frame review of `ANM-VFX-001..009`, `ANM-WORLD-008..010`, `ANM-END-005` at 60 fps; flash-count log. | `TC-A11Y-005` |
| Captions and text alternatives | All story and dialogue is visible text (captions always on for spoken-role equivalents); critical sound cues have text/visual backups; no meaning carried only by sound. | Review every `SFX-*` row's sound-off substitute; captions toggle controls optional auto-description, never hides dialogue; character sounds are non-verbal and non-essential. | `TC-A11Y-006`, `TC-AUD-006` |
| Accessible tutorial | Tutorial follows tutorial rules; verified in standard, sound-off, reduced-motion and 150% text modes; skippable by step 2 and replayable. | Four tutorial mode runs; all 12 prompts readable; Skip works from step 2; Replay Tutorial from Settings; no timer. | `TC-TUT-002`, `TC-TUT-004`, `TC-TUT-005` |
| Pause and exit | Pause or leave safely without losing progress on every screen and platform. | Every screen's Back/pause path follows `screens-and-ui.md` §1.1; pause during resolve commits first; focus loss saves; app kill after settled action loses nothing. | `TC-NAV-001..005`, `TC-SAV-002` |

### 1.1 Accessibility settings summary

`SCR-SYS-01` provides independent, locally saved controls: Music slider, SFX slider, Mute All, Haptics, Reduced Motion, High Contrast, Colourblind-safe Threads, Captions, Text Size (100/125/150%), Show Thread Glyphs (always on, read-only statement). There is no colour remapping beyond the safe thread palette in launch scope; no setting requires a restart; every change applies live and is saved. Defaults: Music 80, SFX 90, Mute off, Haptics on where supported, Reduced Motion off, High Contrast off, Colourblind-safe Threads off (glyphs still always on), Captions on, Text Size 100%.

### 1.2 Flash, motion and photosensitivity details

- No full-screen white flash exists; maximum local glow area is 25% of screen; `ANM-VFX-006` starburst is 192×192 px on 1920×1080 (under 2% of screen).
- `ANM-VFX-008` camera impulse is 4 px horizontal / 3 px vertical, 3 cycles, 180 ms, disabled under reduced motion.
- `ANM-VFX-009` time scaling affects only particles/ambient, never gameplay input, and is disabled under reduced motion.
- Ambient loops move at 4-8 px/s or 1-3 degrees; foreground opacity ≤70%; all pause on popup/pause/weave.
- High contrast plus reduced motion is a supported combination and is the primary visual accessibility test mode.

## 2. Localization

### 2.1 Launch language and scope

| Language | Code | Launch status | Reason | Font coverage |
|---|---|---|---|---|
| English | `en` | **Launch** | Primary audience and copy; small-team launch scope (`DEC-016`, `ASM-016`). | Fraunces + Atkinson Hyperlegible Latin-1 and punctuation; verified glyph coverage; fallback Georgia / Segoe UI |

No other locale ships in the 1.0 build; the language selector lists English and shows other languages as disabled "Coming later" without implying a date. Post-launch languages are `OQ-010`. Right-to-left (Arabic, Hebrew) is **N/A at launch** because no RTL language is included; if one is added, layouts, icons, numbers and fonts require an RTL plan and new tests before enabling.

### 2.2 String keys and text rules

- Every player-facing string uses a unique key: `ui.*` (buttons, labels, settings, toasts), `story.stb_###.line1/line2`, `character.<id>`, `weave.<gate_id>.clue`, `page.<page_id>.name`, `book.<book_id>.title`, `world.<world_id>.name`, `room.<room_id>.name`, `ending_<id>.line`, `bookplate.ending_##`, `tutorial.tut_###`, `error.*`. No display name is used as a lookup key.
- No player-facing text is baked into generated art. The only exceptions are the brand wordmark `AST-UI-060` (an image asset used on menu/store, not a translatable UI control) and the letter-A pictogram `AST-UI-038`.
- Story beats are max two short lines of ≤12 words per line, target age-8 reading level; weaves clues ≤100 characters; buttons allow 2-line wrap; no string concatenation across languages; ICU-style plural keys for counts ("1 of 8 stories", "2 stars", "N more Lamplight").
- Numbers use locale grouping; Lamplight is an integer 0-999; no currency symbol, date or time is displayed in gameplay; save timestamps are not shown.
- Fonts: Fraunces and Atkinson Hyperlegible licensed under SIL OFL 1.1; fonts are recorded in the licence register; no missing glyphs in the English table.

### 2.3 Expansion and layout

- Allow **30-40% expansion** for all body, button, caption and ribbon text; test pseudo-localization at **140%** of English length using accented/bracketed strings.
- Dialogue band grows upward from 280 px to 380 px max at 150% text without covering the top Pause button; Bindery clue strip scrolls if needed; buttons wrap to two lines and grow to 132 px; cards and atlas detail panels scroll; no action is ever pushed off-screen.
- Layout matrix: 1280×720, 1920×1080, 2340×1080, 2560×1080, 2048×1536 at 100% and 150% text and at 140% pseudo-localized length.

### 2.4 Workflow

1. All strings authored in key tables in `Assets/Data/Strings/en.json`; keys extracted/checked against code and data by CI (`TC-LOC-001`).
2. Run pseudo-localization (140% expansion, accented characters) in a development build; test 5-resolution matrix and 150% text (`TC-LOC-002`).
3. Before any additional launch language: translation by a native speaker with child-appropriate language review, font glyph coverage, in-context screenshot QA and locale-specific layout; store metadata localized separately.
4. Content check: age-appropriate language and cultural review for each locale; no idioms that break the story; no text in art to redraw.
5. Store listings and metadata use the same localized strings; screenshots show the real localized build.

## 3. Accessibility and localization acceptance criteria

- [x] Every accessibility item has a measurable acceptance criterion and a linked test case in §1.
- [x] Sound-off and reduced-motion playthroughs are in the test plan (`TC-A11Y-004`, `TC-A11Y-006`).
- [x] Colourblind variants, high-contrast mode and photosensitivity review are specified (`TC-A11Y-002`, `TC-A11Y-003`, `TC-A11Y-005`).
- [x] Keyboard-only/gamepad flow and screen-reader labels are specified (`TC-A11Y-007`, `TC-A11Y-009`).
- [x] Launch language (English), fonts, RTL N/A reason, 30-40% expansion rule and string-key workflow are specified.
- [x] No player-facing text is baked into images; the two documented exceptions are brand/pictogram assets, not translatable UI.
- [x] Settings contain independent music, SFX, mute, haptics, reduced-motion, high-contrast, colourblind, captions and text-size controls.
- [x] Touch targets and focus order are measured by specification; one-hand reach and real-device measurement are in `TC-A11Y-010`.
- [ ] Physical-device verification of contrast, touch bounds, screen reader, reduced-motion comfort, photosensitivity and pseudo-localization — **HOLD — verification pending**; no build exists yet.

## 4. Compliance note

This file implements `modules/accessibility-and-localization.md`: every required area has a measurable rule and test ID, launch language and fonts are chosen, RTL is explicitly N/A at launch, and the workflow/expansion rules are concrete. Contrast values come from the token table in `screens-and-ui.md` §5 and were computed, not estimated. No accessibility result is claimed beyond design measurement; real-device and playtest evidence is recorded as `HOLD` until tests run.
