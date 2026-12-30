# Art Direction, 2.5D Look and Asset Pipeline

Owns art direction, the 2.5D look system, the asset contract and production workflow. The complete 206-row base asset register lives in [`data/asset-register.csv`](data/asset-register.csv); every generated output prompt lives in `asset-engine.md`. UI layout and component state usage live in `screens-and-ui.md`; animation and audio live in `animation-audio.md`.

## 1. Art direction

### 1.1 Pillars and references

- **Five reference adjectives:** tactile, candlelit, papercraft, inked, wonder-worn.
- **Six reference images in words:** a pop-up book opening into layered paper hills with warm footlights; a rain-streaked bookshop window glowing amber from inside; a hand-stitched leather spine with raised bands and a brass corner; a drop of indigo ink curling into a gold thread across cream paper; a miniature theatre set built from cut paper, fabric scraps and balsa wood; a bundle of worn letters tied with teal ribbon and sealed in gold wax.
- **Mood board colours:** parchment #F4E6C8, cream #FFF6E3, ink #243047, teal #2F6F6A, amber gold #D9A441, coral #D86A5A, deep plum #6B4E71, slate blue #44546A. Each world adds a restricted palette (see §1.4) while keeping parchment/ink/teal/gold as the product anchor.
- **Shape language:** rounded paper corners, deckled edges, folded page corners, stitched ribbons, brass pins, circular glyph seals, low 8 px paper bevels, 4 px ink contours. No sharp chrome, glassmorphism, neon wireframes or flat unshaded rectangles in final art.
- **Material language:** matte paper and gouache with subtle fibre grain; warm wood with directional grain; worn leather with soft specular band; brass with a narrow sharp highlight; woven cloth; wax seals. Materials are identified by highlight shape and texture, not only colour.
- **Lighting:** one fixed top-left 45-degree warm key light on every asset, including UI; lit top-left edge, shaded bottom-right edge, soft shadow to the bottom-right. Glows are local and additive (lantern, page, door); never full-screen.
- **Scale and camera:** side-view orthographic diorama; characters about 220 px tall on the 1080p stage, props 80-420 px, world layers 1920×1080; book/page/UI assets designed for 16:9 landscape; camera never rotates.
- **Readability:** large silhouettes and signature props (Noah's scarf and satchel, Scribble's comma tail, Wren's wide coat and compass, Quill's tall coat and red pen); every gameplay state carries a shape/icon/pattern backup; 4 px ink outline separates characters from every world background.

### 1.2 Dimension and representation

- **Dimension:** 2.5D: 2D layered side-view diorama with 3D-looking rendered sprites and soft-depth presentation. No runtime 3D meshes; the world is a 2D stage with four parallax planes plus a restored overlay. Motion is 2D translation of layers and sprite-sheet characters.
- **Camera:** orthographic side view; horizontal follow in worlds; 8% zoom for Story Weave; static framing in hub and results. The art must read at the gameplay framing and at 50% thumbnail size.

### 1.3 Hub and world visual changes

- **Hub:** starts dim but warm, with faded room sketches and eight empty shelf sockets; each restored book adds one coloured cover, each restored room swaps a sketch for full candlelit paint (`AST-HUB-005..009`), and the Blank Book glows from 0/8 to ready at 7/7. Post-game adds dawn light, the Library title and Quill reading by the window.
- **Worlds:** each begins with its far/mid/near layers desaturated to about 35% saturation under a cool teal-grey Silence wash. Gate A/B/C heal one third each (colour returns, props rise, NPC pose opens); after the Heart Page, the `AST-WORLD-*-restored` overlay and full-colour foreground replace the wash. Restored overlays are additive and always anchored to the near lane.
- **Characters:** rescued characters appear in the hub only after their book is restored; their hub cameo uses the same portrait and idle sheet as their world appearance so identity is continuous.

### 1.4 Eight world identities

| World | Book | Palette | Signature instrument / ambient motif | Restored landmark |
|---|---|---|---|---|
| `WLD-01` The Tidewright's Map | `BOOK-01` | Fog teal, sea blue, coral, brass gold, parchment | Fiddle; drifting fog, rope coils, distant gulls | Ship under full sails at sunrise, gold lighthouse beam, paper gulls |
| `WLD-02` The Clockwork Sparrow | `BOOK-02` | Slate blue, rain grey, brass amber, warm window gold, deep teal | Music box; rain chains, turning gear silhouettes | Lit clocktower with moving hands, glowing brass sparrow, sparkling mist |
| `WLD-03` The Kingdom That Forgot Dreaming | `BOOK-03` | Plum, deep evening blue, moon gold, soft rose, cream | Flute and harp; folded paper stars, drifting dream motes | Castle and town lit gold, dream creatures, paper stars unfurling |
| `WLD-04` The Orchard of Echoes | `BOOK-04` | Autumn amber, moss green, dusty rose, parchment, warm brown | Viola; drifting leaves, hanging echo rings | Blooming paper orchard, rising echoes, new sapling, lullaby arch |
| `WLD-05` The City Under Glass | `BOOK-05` | Ice blue, frost white, violet, amber signal, glass teal | Glass marimba; frost ferns, snow-globe reflections | Thawed luminous city, amber mag-rail lines, moving crowd, sunrise through dome |
| `WLD-06` The Night Market of Lost Names | `BOOK-06` | Plum, lantern gold, rose, teal awning, deep indigo | Oud-like plucks and clarinet; hanging blank name tags, paper lanterns | Blooming gold lanterns, shining name tags, star-confetti arch |
| `WLD-07` The Margin | `BOOK-07` | Parchment, ink, teal, coral, warm hearth gold | Accordion; ink-line flourishes, torn-paper corners | Completed patchwork refuge, glowing rescue doors, hearth light, paper bunting |
| `WLD-08` The Book of Noah | `BOOK-08` | Cream paper, dawn gold, sky blue, rose dawn, ink | Solo piano; ruled sky lines, gold ink flourishes | Handwritten ink-light sky, dawn doorway into the bookshop, golden letter confetti |

**Content to avoid:** photorealism, horror, gore, weapons, gambling/casino/slot imagery, social-media or chat UI, loot-box sparkle, neon cyberpunk even in `WLD-05`, existing IP, baked text in art, and colour-only gameplay coding.

## 2. Asset contract

Every row in `data/asset-register.csv` records the contract fields below. This is a 2D/2.5D project, so 3D mesh, rig, LOD and collision fields are explicitly `N/A — 2D sprite`.

| Field | Content |
|---|---|
| Asset ID | `AST-<AREA>-<NNN>`; areas `UI`, `HUB`, `WORLD`, `CHAR`, `OBJ`, `VFX`, `STORE`; state suffix only in `asset-engine.md` output IDs (`-pressed`, `-focused` and similar) |
| Name | Human-readable asset name |
| Purpose | In-game use and consuming screen/world/beat |
| Dimension | `2.5D` for gameplay/world art; UI and store art use the same depth language |
| Representation | `sprite`, `rendered_sprite`, `ui`, `vfx`, `other` (store art); no `mesh` |
| Format | PNG with alpha for sprites/UI/VFX; opaque PNG for background layers and store art; WAV for audio lives in `animation-audio.md` |
| Size / resolution | Exact pixel dimensions; 1920×1080 for layers, 512×512 for portraits, 256×320 for page cards, 128×128 for icons, exact store dimensions |
| Pivot / origin | Centre, bottom-left, bottom-centre or top-left as listed; 9-slice border in import settings |
| Import settings | PPU 100, bilinear, mipmaps off, compression policy, 9-slice border, sorting layer/order, parallax factor |
| Variants / states | UI states, world layers, page/card names; full multi-state expansion is in `asset-engine.md` |
| Licence / source | Project-owned original work unless a licence entry replaces it; no third-party art is currently used |
| Acceptance check | Concrete identity, dimension, transparency, palette, readability, pivot and no-text checks |
| Generation prompt | Standalone prompt row(s) in `asset-engine.md`, generated from `tools/spec_data.py`; never "same as previous" |

**2D-specific fields:** transparency (required for UI, characters, objects, VFX; opaque for far/mid/near layers and store art; transparent foreground layers with under-30% edge coverage), atlas family (`UI-1..5`, `GP-1..5`, `VFX-1`; per-world atlases), 9-slice borders (recorded in import settings), and sorting/depth (recorded in import settings).

**Audio contract** is owned by `animation-audio.md` and uses the same stable IDs plus `asset-engine.md` prompt rows.

## 3. 2.5D look system

This is the authoritative look-token table. Every UI screen, world layer, character, object, VFX and generation prompt applies it by reference.

| Rule | Exact specification |
|---|---|
| Faux lighting | Fixed top-left **45 degrees**; warm key light #FFF1D0. Every sprite draws a **3-4 px** lit highlight on the top-left edge and a **5-8 px** shaded edge on the bottom-right; shadow direction bottom-right. No asset may imply a different light source. |
| Bevels and extrusion | Buttons **8 px** bevel (primary/secondary), **6 px** (icon buttons, panels), popups **8 px**, cards **4 px**, slots **3 px**. Highlight #FFF6E3 at 70%, side shadow #1B2233 at 30%, bottom lip uses the darker face token. Store/key art uses the same bevel logic at 2-4× scale. |
| Layered depth | UI: **3 layers** (soft shadow, body gradient, highlight/inner detail) plus optional rim light. Characters: **3 layers** (cast shadow, body, highlight/ink detail). World: **4 parallax layers** (far, mid, near, foreground) + restored overlay. |
| Soft drop shadows | Offset **6 px right, 8 px down**; blur **12 px**; colour #1B2233 at **28%** for cards, 22% for panels, 32% for popups/gameplay props. Hover raises to 12/16 px at 32%; pressed shrinks to 2 px. |
| Gradients and gloss | **3-stop** vertical gradients: top face token +6% lightness, middle token, bottom token −8 to −12% lightness. Soft specular band on brass/leather; flat fills only in tiny icons and particles. |
| Ink and outline | **4 px** #243047 outline with rounded joins at 1080p on characters, props, buttons, panels and cards; **1.5 px** darker inner contour (#1B2233) on major panels; page cards and covers use 3-4 px. Outlines scale with sprite export, not with screen text. |
| Perspective cues | Cards/popups have an **8-12% taller top face** and 0-2 degree tilt; pressable elements tilt **3 degrees** on press (`ANM-UI-004`); no true vanishing-point perspective in the side-view stage. |
| Texture and material | Paper grain/soft noise at 6-12% opacity; wood directional grain; brass narrow specular streak; woven fabric micro-pattern at 8%; gouache brush variation at 4-8%; no photo textures. |
| Parallax and atmosphere | Hub and each world: far **0.15**, mid **0.40**, near **0.80**, foreground **1.20** (`ASM-020`); restored overlay 1.00. Four distinct depth layers minimum per hub/world. Reduced motion sets all parallax to 0. |
| Pressed / raised feel | Controls look raised by bevel height and translate down by that exact height on press (8 px primary/secondary, 6 px icon); shadow 8→2 px; spring back over 180 ms with 4% overshoot (`ANM-UI-004`, `ANM-UI-005`). |
| UI depth stack | **E0** in-world/paper: bevel 0, no shadow, border 0. **E1** panels/cards: bevel 4-6 px, shadow 4/6 blur 10, border 3 px. **E2** popups: bevel 8 px, shadow 8/12 blur 18, border 4 px. **E3** toasts/tooltips: bevel 8 px, shadow 10/16 blur 24, border 4 px. |
| Consistency guard | Every visual generation prompt repeats top-left 45 degrees, 4 px #243047 outline, 3-layer paper depth, soft 6/8 shadow, 6-12% grain/gradient and the palette tokens. Every asset is reviewed in the real camera/Canvas, never from generator output alone. |
| Accessibility guard | Depth effects obey contrast, non-colour-signal, photosensitivity and reduced-motion rules in `accessibility-localization.md`; high-contrast mode strengthens outlines to 6 px, removes texture noise and raises contrast; flat fallback keeps identical silhouettes without shadow/tilt motion. |

**9-slice depth build note:** for a 9-slice panel (for example `AST-UI-001`, border 96 px), build four layers in the source file: outer soft shadow (not inside the sliced border), body gradient with a 3 px ink border, top 3 px highlight, and inner paper lip; keep the 9-slice border outside the highlight and text area. The Unity `Image` uses the sliced sprite at E1; a popup adds the E2 shadow or a slightly larger dark outer sprite. Every button follows the same order: shadow, body gradient, bevel highlight, optional inner stitch, icon/label.

## 4. Asset inventory and budgets

| Family | Base assets | Generated outputs | Notes |
|---|---|---|---|
| `AST-UI-001..060` | 60 | 102 | Frames, buttons with 4-5 states, slots, 29 icons, markers, logo. UI states expanded one row each in `asset-engine.md` Batch 1. |
| `AST-HUB-001..011` | 11 | 11 | 4 hub layers, 5 restored room overlays, Blank Book, shelf wall with 8 cover sockets and 4 trinket plinths. |
| `AST-WORLD-001..040` | 40 | 40 | 8 worlds × (far, mid, near, foreground, restored overlay). |
| `AST-CHAR-001..012` | 12 | 12 | Dialogue portraits for Noah, Scribble, Mara, Wren, Quill, Tock, Lumi, Orin, Vale, Nima, The Stray, The First Line. Full-body motion is in the 25 `ANM-CHAR` sheets. |
| `AST-OBJ-001..061` | 61 | 61 | 3 leaf tiers, 29-glyph thread atlas, blank page back, 32 page cards (8 books × 4), 9 covers, 8 Keepsake Notes, 4 shelf trinkets, stack top, brass stamp, Heart Page pedestal. |
| `AST-VFX-001..012` | 12 | 12 | Merge spark, bind ribbon, tear shard, heal wash, six combo-step particles, keepsake glimmer, star burst. |
| `AST-STORE-001..010` | 10 | 10 | App icon, adaptive icon foreground, Play feature graphic, five Steam capsules, library hero, press key art. Screenshots and video are source-only capture plans (`AST-SHOT-001..006`, `AST-VIDEO-001`). |
| **Total** | **206** | **248 visual** | Plus 25 character sheets, 132 SFX variants and 22 music tracks = **427 generated outputs**; 2 fonts + 6 screenshots + 1 video = **9 source-only items**. |

### 4.1 Source, atlas and import standards

- **Naming:** `ast_<area>_<nnn>_<name>_<state>.png`; source files `ArtSource/<Area>/<asset_id>/<asset_id>_<state>.psd` or `.kra`; exported sprites `Assets/Art/<Area>/`; animation sheets `Assets/Art/Characters/Sheets/<anim_id>_sheet.png`.
- **Atlases:** UI-1 (frames, buttons, cards, slots) max 2048×2048; UI-2 (icons, slots, ring, progress) max 2048×2048; UI-3 icons separate if needed; UI-4 markers; UI-5 portraits if not individual. GP-1 leaves/stack/stamp, GP-2 32 page cards (two atlases if needed at 2048×2048), GP-3 covers, GP-4 notes/trinkets, GP-5 Heart pedestal and generic props. VFX-1 small sprite pool. Padding 4 px, no mipmaps, no rotation, tight packing.
- **Compression:** UI atlases uncompressed RGBA32 for crisp text-adjacent edges; painted page/card/world atlases high-quality compressed (BC7 on desktop, ASTC 6×6 on mobile); VFX high-quality compressed; sRGB profile; alpha is transparency for sprites; background layers opaque (no alpha channel) to save memory.
- **PPU/pivot:** PPU 100; pivots and 9-slice borders exactly as in the register; `Sprite (2D and UI)` for UI; `Sprite (2D and UI)`/`Default` for world sprites; `Full Rect` mesh; tight mesh off for backgrounds.
- **Source retention:** keep layered or vector source for every generated/commissioned asset; a source file without layers is not accepted.

### 4.2 Memory, storage and build-size budgets (`ASM`)

| Budget | Low-end Android | Mid Android / iOS | High Android / Windows | Notes |
|---|---|---|---|---|
| Active UI atlas memory | ≤ 40 MB | ≤ 48 MB | ≤ 64 MB | Uncompressed UI-1..5, resident |
| Hub layer memory (Hub scene) | ≤ 18 MB | ≤ 24 MB | ≤ 32 MB | 4 layers + room overlays + covers |
| Active world layer memory | ≤ 36 MB | ≤ 44 MB | ≤ 56 MB | One world loaded at a time; others unloaded |
| Character/VFX active memory | ≤ 8 MB | ≤ 10 MB | ≤ 12 MB | Sheets + VFX atlas |
| Fonts | ≤ 2 MB | ≤ 2 MB | ≤ 3 MB | Latin subset |
| Total texture budget during world | ≤ 100 MB | ≤ 124 MB | ≤ 156 MB | Under the engine working-memory ceilings in `technical-plan.md` |
| Install/download target | ≤ 450 MB | ≤ 500 MB | ≤ 800 MB | APK/AAB, IPA, Windows depot; verify current store limits (`POL-001`, `POL-006`, `POL-010`) |

### 4.3 Asset production workflow

1. Search the project and library first. No reusable art exists in the workspace, so every asset is `NEW` and project-owned (`reuse-register.csv`).
2. Generate or create from the `asset-engine.md` prompt and its acceptance check, one asset family at a time with a consistent seed and style anchor.
3. Check licence/provenance for any sourced, commissioned or AI-assisted item and record it in the release-legal licence register.
4. Validate silhouette, scale, perspective, palette, outline, layers and 9-slice border against the acceptance check.
5. Import into the real Unity camera/Canvas and inspect at 100%, 150% UI text and the 5-resolution matrix. Never approve from generator output alone.
6. For animation sheets, verify exact grid, frame count, identity consistency, loop seam, pivot and per-frame shadow; record rejected work and fixes.
7. Keep or produce layered source; export to the atlas; run the asset validator (names, dimensions, transparency, missing prompt, no `TEMP-ASSET`).
8. Sign off family by family in the asset review log (design/art lead) before beta.

### 4.4 Placeholder policy

- Prototype greyboxes use `TEMP-ASSET-<AREA>-<NN>` IDs and simple flat colours/shapes; they may be used only in the prototype and vertical slice.
- `TEMP-ASSET` IDs are not listed in this pack as shippable assets. Every temporary must be replaced before beta; the release asset audit fails on any remaining `TEMP-ASSET` reference.
- The final pack contains zero `TEMP-ASSET` IDs and zero missing prompts.

## 5. Acceptance criteria

- [x] Art direction pillars, five adjectives, six references, shape/lighting/material language, world differentiation and content to avoid are defined.
- [x] Every asset row has all contract fields and a concrete acceptance check in `data/asset-register.csv` (206 rows); 3D fields are explicit `N/A — 2D sprite`.
- [x] 2D assets have pivots, slicing/atlas and import settings; 2.5D look tokens cover light, bevels, layers, shadows, gradients, outline, perspective, texture, parallax, press feel, elevation stack and guards.
- [x] Hub and all 8 worlds have at least far/mid/near + foreground layers plus a restored overlay.
- [x] Naming, atlas, compression, resolution, import and memory standards are specified.
- [x] Reuse audit completed: no existing runtime art library or matching asset exists; all art is `NEW`.
- [x] Placeholder policy is explicit; no `TEMP-ASSET` remains in final pack and replacement is required before beta.
- [x] Reward-hit colours reference `reward-map.md` steps 1-6 and `AST-VFX-005..010`; they are never resting UI.
- [ ] Final generated/commissioned assets are visually approved in-engine — **HOLD — awaiting asset production and in-engine review**; this design package does not claim any image file has been produced.

## 6. Compliance note

This file implements `modules/art-and-asset-pipeline.md` for the Standard preset: art direction, full 2.5D look system, asset contract, inventory summary, mesh/rig/LOD/collision N/A rules, naming/atlas/import standards, budgets, workflow, placeholder policy and acceptance checklist. All counts come from `tools/spec_data.py` and `data/spec.json`; all individual assets are in `data/asset-register.csv` and every generated output prompt is in `asset-engine.md`. The only unchecked acceptance item is visual production/review evidence, honestly marked `HOLD`.
