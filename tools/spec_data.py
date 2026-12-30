#!/usr/bin/env python3
"""Single source of truth for Bookstore Merge asset, animation, audio and haptic specifications."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / ".docs" / "gameplan"
BOOKS = json.loads((BASE / "data" / "books.json").read_text(encoding="utf-8"))

STYLE_ANCHOR = (
    "2.5D candlelit papercraft storybook style; 2D game art with soft 3D-like depth, not a 3D render; "
    "fixed top-left 45-degree warm light, lit top-left highlight and shaded bottom-right; "
    "layered body, highlight and shadow (3 layers), gentle vertical gradients, subtle gouache and paper grain; "
    "soft drop shadow offset 6 px right and 8 px down at 28% opacity; 4 px ink outline #243047 with rounded joins; "
    "palette anchored on parchment #F4E6C8, warm cream #FFF6E3, ink #243047, teal #2F6F6A, amber gold #D9A441 and coral #D86A5A; "
    "original design; crisp silhouette readable at 25% size"
)
NEGATIVE = (
    "text, lettering or gibberish words unless explicitly requested, watermark, signature, logo, existing IP or franchise character, "
    "photorealism, 3D mesh render, cropped subject, extra limbs, off-palette neon, harsh flat outline, duplicate objects, blur, JPEG artifacts, "
    "unrequested UI frame, gambling or slot imagery"
)
FORBIDDEN_UI = "No baked text, no numbers, no watermark, no signature, no logo, no existing IP, no photorealism, no flat unshaded rectangle."


def a(*parts: str) -> str:
    return "; ".join(p.strip().rstrip(";") for p in parts if p and p.strip()) + "."


# ---------------------------------------------------------------------------
# Worlds
# ---------------------------------------------------------------------------
WORLDS = [
    {
        "id": "WLD-01", "book": "BOOK-01", "name": "The Tidewright's Map", "short": "tidewright",
        "palette": "fog teal #6FA6A0, sea blue #3F7C8C, coral #D86A5A, brass gold #D9A441, parchment #F4E6C8",
        "far": "distant fogbank over a calm pirate cove, a tall lighthouse silhouette at the right third, pale dawn horizon and two tiny seabirds",
        "mid": "a beached wooden pirate ship with furled sails and a rope-and-plank dock behind the walk lane, coiled ropes and a chart table",
        "near": "a sandy cove walk lane running left to right, a captain's table at 24 percent, a rope bridge at 52 percent, a ship's gangplank at 82 percent",
        "foreground": "framing dark teal rope coils, palms and drifting fog curls at the bottom corners and side edges, leaving the centre open",
        "restored": "the pirate ship under full cream sails at sunrise, a gold lighthouse beam, floating paper gulls and warm lamps along the dock",
    },
    {
        "id": "WLD-02", "book": "BOOK-02", "name": "The Clockwork Sparrow", "short": "clockwork",
        "palette": "slate blue #44546A, rain grey #7F8FA6, brass amber #D9A441, warm window gold #F2C66D, deep teal #2F6F6A",
        "far": "rain-veiled clocktower skyline at half past midnight, a huge clock face with stopped hands, brass weather vanes and soft amber windows",
        "mid": "clustered rooftops and a clocktower workshop behind the walk lane, with exposed brass gears, drainpipes and a small gear-shaped keyhole",
        "near": "a rain-slick rooftop walk lane left to right, a gear keyhole pillar at 24 percent, a sparrow perch at 52 percent, a bell frame at 82 percent",
        "foreground": "dark slate roof tiles, hanging rain chains and two blurred brass gear edges at the frame corners, leaving the centre open",
        "restored": "the great clocktower lit gold with turning hands, a small brass sparrow glowing blue-gold in flight, rain turned to sparkling mist",
    },
    {
        "id": "WLD-03", "book": "BOOK-03", "name": "The Kingdom That Forgot Dreaming", "short": "kingdom",
        "palette": "plum #6B4E71, deep evening blue #2E3A59, moon gold #E7B84E, soft rose #C05A7A, cream #FFF6E3",
        "far": "a storybook castle on a hill at dusk under a deep plum sky, unlit lantern spires, folded paper stars and a pale sleeping moon",
        "mid": "a fairy-tale town of crooked roofs and empty lantern posts behind the walk lane, a dreamer's crown pedestal and a covered morning bell",
        "near": "a cobblestone walk lane left to right, a lantern post at 24 percent, a crown pedestal at 52 percent, a bell arch at 82 percent",
        "foreground": "dark plum bramble silhouettes, curled paper vines and hanging unlit lanterns at the corners, leaving the centre open",
        "restored": "the castle and town blazing with warm gold windows, drifting translucent dream creatures, unfurling paper stars and a ringing morning bell",
    },
    {
        "id": "WLD-04", "book": "BOOK-04", "name": "The Orchard of Echoes", "short": "orchard",
        "palette": "autumn amber #D98B3F, moss green #6F8F5A, dusty rose #C06A78, parchment #F4E6C8, warm brown #7A5A42",
        "far": "rolling autumn hills and a distant orchard under a soft amber sky, floating ring-shaped echo lanterns among the tree crowns",
        "mid": "twisted orchard trees hung with glowing echo rings behind the walk lane, a seed patch, a listening tree and a small wooden flute stand",
        "near": "a leaf-strewn orchard walk lane left to right, a seed patch at 24 percent, a hollow listening tree at 52 percent, a lullaby arch at 82 percent",
        "foreground": "dark autumn branches with drifting leaves and soft echo rings at the top corners and bottom edge, leaving the centre open",
        "restored": "the orchard in full bloom with paper blossoms, rising golden echoes, a new sapling and warm lanterns gathered into a lullaby arch",
    },
    {
        "id": "WLD-05", "book": "BOOK-05", "name": "The City Under Glass", "short": "glass",
        "palette": "ice blue #7FB6D9, frost white #EAF4FA, violet #7B5EA7, amber signal #F2B45A, glass teal #4F9AA6",
        "far": "a futuristic domed city inside a giant curved glass snow-globe, frozen towers, a silent antenna spire and soft violet aurora",
        "mid": "sleek teal-and-ice towers with frosted glass bridges behind the walk lane, paused silhouettes of citizens, a glass key lock and a snow bank",
        "near": "a frosted mag-rail walk lane left to right, a silent antenna tower at 24 percent, a glass door at 52 percent, a snow-globe heart arch at 82 percent",
        "foreground": "curved glass reflections, frost ferns and frozen snow-globe rim arcs at the frame edges, leaving the centre open",
        "restored": "the glass city thawed and luminous, moving amber mag-rail lines, a crowd of tiny smiling silhouettes and a warm sunrise through the dome",
    },
    {
        "id": "WLD-06", "book": "BOOK-06", "name": "The Night Market of Lost Names", "short": "market",
        "palette": "plum #6B4E71, lantern gold #E7B84E, rose #C05A7A, teal awning #2F6F6A, deep indigo #2E3A59",
        "far": "a moonlit bazaar skyline of domes and striped awnings, strings of unlit paper lanterns, a soft rose horizon and hanging blank name tags",
        "mid": "crowded night-market stalls with brass scales, tag racks and covered carpets behind the walk lane, one dark lantern stall at the left",
        "near": "a patterned stone walk lane left to right, a stall lantern hook at 24 percent, a name-tag stall at 52 percent, a lantern arch at 82 percent",
        "foreground": "dark plum awning fringes, hanging blank tags and soft paper lantern silhouettes at the top corners, leaving the centre open",
        "restored": "the night market glowing with blooming gold lanterns, name tags shining gold, confetti of tiny stars and a welcoming arch of light",
    },
    {
        "id": "WLD-07", "book": "BOOK-07", "name": "The Margin", "short": "margin",
        "palette": "parchment #F4E6C8, ink #243047, teal #2F6F6A, coral #D86A5A, warm hearth gold #E7B84E",
        "far": "an endless cream page edge with ruled ink lines, a patchwork horizon stitched from rescued-world scraps and a soft teal glow at the fold",
        "mid": "a patchwork refuge built from mismatched storybook rooms behind the walk lane, six small doors in different world colours and a patchwork doorframe",
        "near": "a paper-path walk lane left to right, a patchwork doorway at 24 percent, a key pedestal at 52 percent, a stone hearth at 82 percent",
        "foreground": "large ink-line flourishes, torn-paper corners and curling margin doodles at the frame edges, leaving the centre open",
        "restored": "the patchwork refuge complete and cozy, warm hearth light, every small world door glowing, paper bunting and a proud paper crown on a hook",
    },
    {
        "id": "WLD-08", "book": "BOOK-08", "name": "The Book of Noah", "short": "noah",
        "palette": "cream paper #FFF6E3, dawn gold #F2C66D, sky blue #6FA6C2, rose dawn #E6A08A, ink #243047",
        "far": "a vast blank-book sky at dawn with soft ruled lines, a low gold sun on the horizon and faint handwritten ink curves turning into clouds",
        "mid": "giant open paper hills and a blank-page arch behind the walk lane, a single gold ink line running across the sky, an open doorway frame and a pen rest",
        "near": "a clean cream paper walk lane left to right, a first-line desk at 24 percent, a two-path fork sign frame at 52 percent, a turning-page arch at 82 percent",
        "foreground": "curled page corners, a giant quill feather edge and soft gold ink flourishes at the frame edges, leaving the centre open",
        "restored": "the blank book filled with warm handwritten ink-light across the sky, a doorway of sunrise opening into a cozy bookshop, confetti of tiny golden letters",
    },
]
WORLD_BY_ID = {w["id"]: w for w in WORLDS}

# ---------------------------------------------------------------------------
# Asset inventory (base rows)
# ---------------------------------------------------------------------------
ASSETS: list[dict] = []


def add_asset(asset_id: str, name: str, category: str, purpose: str, representation: str, fmt: str, size: str,
              pivot: str, imp: str, variants: list[str], subject: str, acceptance: str,
              dimension: str = "2.5D", state_subjects: dict[str, str] | None = None,
              state_specs: dict[str, str] | None = None, prompt_extra: str = "", single_suffix: bool = False,
              source_note: str = "Generated for this project; human review required"):
    ASSETS.append({
        "asset_id": asset_id, "name": name, "category": category, "purpose": purpose, "dimension": dimension,
        "representation": representation, "format": fmt, "size": size, "pivot": pivot, "import_settings": imp,
        "variants": variants, "licence": "Project-owned (original work)", "source": source_note,
        "subject": subject, "acceptance": acceptance, "state_subjects": state_subjects or {},
        "state_specs": state_specs or {}, "prompt_extra": prompt_extra, "single_suffix": single_suffix,
    })


# ---- UI assets (AST-UI-001..060) -----------------------------------------
UI_DEFS = [
    ("AST-UI-001", "Parchment panel", "UI frame", "Base 9-slice panel for cards, panels and paper surfaces", "UI", "PNG alpha", "512x512 px", "centre; 9-slice border 96 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, no mipmaps, 9-slice", ["default"],
     "a warm parchment sheet panel with softly deckled edge, teal ribbon corner accents and a raised inner paper lip", "9-slice border 96 px; corners survive stretch to 1920 px; contrast of ink text on parchment >= 10:1"),
    ("AST-UI-002", "Primary button", "UI button", "Primary actions: Continue, Bind Story, Bind Book, Confirm", "UI", "PNG alpha", "512x220 px", "centre; 9-slice border 64 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice, sliced border 64", ["default", "pressed", "disabled", "focused"],
     "a raised teal #2F6F6A storybook primary button plaque with gold #D9A441 corner studs, 8 px bevel and soft shadow", "All 4 states exist; pressed shifts face down 8 px; focus ring #1D5FA8 visible; label safe area 380x120 px"),
    ("AST-UI-003", "Secondary button", "UI button", "Secondary actions: Back, Shop, Replay, Collection", "UI", "PNG alpha", "512x220 px", "centre; 9-slice border 64 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice", ["default", "pressed", "disabled", "focused"],
     "a raised warm cream #FFF6E3 storybook secondary button plaque with teal edge binding and 6 px bevel", "All 4 states exist; ink label contrast >= 10:1; focus ring visible on parchment"),
    ("AST-UI-004", "Round icon button", "UI button", "Icon-only actions: Pause, Hint, Undo, Reset, Close", "UI", "PNG alpha", "192x192 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed", ["default", "pressed", "disabled", "focused"],
     "a round raised brass-rimmed teal icon button medallion with paper inset and 6 px bevel", "Outer diameter 192 px = 96 dp at 2x; all 4 states; icon inset clear at 35% size"),
    ("AST-UI-005", "Tab button", "UI button", "Settings tabs and Collection tabs", "UI", "PNG alpha", "384x132 px", "centre; 9-slice border 40 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice", ["default", "selected", "disabled", "focused"],
     "a raised paper tab with stitched teal border and folded top corner", "Selected state has gold underline and raised 4 px; all 4 states; label fits 30% expansion"),
    ("AST-UI-006", "Toggle switch", "UI control", "Audio, haptics, reduced motion, high contrast, colourblind and captions toggles", "UI", "PNG alpha", "240x120 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed", ["on", "off", "disabled", "focused"],
     "a paper-and-brass toggle switch with an ink knob and stitched track", "On/off differ by knob position AND gold fill AND check/cross glyph; 48 dp minimum target"),
    ("AST-UI-007", "Book card", "UI card", "Shelf and Story Atlas book selection card", "UI", "PNG alpha", "384x560 px", "centre; 9-slice border 48 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice", ["locked", "available", "restoring", "restored", "selected"],
     "a framed storybook card with a paper mat, brass corner mounts and a book-cover window", "All 5 states; locked shows lock glyph; restored shows star row and gold rim; label area 320x86 px"),
    ("AST-UI-008", "Contents Card slot", "UI slot", "Four required-page slots on the Contents Card", "UI", "PNG alpha", "240x300 px", "centre; 9-slice border 36 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice", ["empty", "filled", "valid", "invalid"],
     "a cream paper slot frame with a thread-medallion inset, three notch pips and a soft inner shadow", "All 4 states; empty shows thread glyph + tier notches; filled shows page art; state differs by shape as well as colour"),
    ("AST-UI-009", "Portrait frame", "UI frame", "Dialogue portrait frame", "UI", "PNG alpha", "512x512 px", "centre; 9-slice border 64 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice", ["default"],
     "an oval-topped storybook portrait frame in teal lacquer and brass with paper mat", "Portrait safe area 400x400 px; works at 150% text"),
    ("AST-UI-010", "Popup frame", "UI frame", "Confirmation, hint and information popups", "UI", "PNG alpha", "768x768 px", "centre; 9-slice border 80 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice", ["default", "compact"],
     "a raised layered parchment popup frame with dark teal outer binding, gold corner caps and paper inner lip", "Default and compact states; popup shadow meets elevation level 2; text safe area respects 96 px border"),
    ("AST-UI-011", "Toast frame", "UI frame", "Non-blocking toast messages", "UI", "PNG alpha", "640x160 px", "centre; 9-slice border 48 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice", ["default"],
     "a slim rounded ink-blue toast plaque with cream paper label area and a small gold pin", "Text contrast >= 10:1; no blocking input; reads at 150% text"),
    ("AST-UI-012", "Progress bar", "UI control", "Book restoration progress and loading", "UI", "PNG alpha", "512x64 px", "centre; 9-slice border 24 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice", ["track", "fill"],
     "a recessed paper track and a separate gold-and-teal ribbon fill with stitched edge", "Track and fill align at 1 px; fill readable without colour via diagonal weave pattern"),
    ("AST-UI-013", "Star icon", "UI icon", "Book star rating", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-1", ["empty", "filled"],
     "a plump folded-paper five-point star with brass outline", "Empty vs filled differ by fill AND inner check-like fold; 3-star row has 12 px spacing"),
    ("AST-UI-014", "Lamplight chip", "UI display", "Lamplight counter on hub and result screens", "UI", "PNG alpha", "256x96 px", "centre; 9-slice border 40 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice", ["default"],
     "a cream pill chip with a small glowing amber lantern icon and ink border", "Icon sits left; numeric label area 130x64 px; icon readable at 32 px"),
    ("AST-UI-015", "Slider", "UI control", "Volume sliders in Settings", "UI", "PNG alpha", "384x96 px", "left-centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed", ["track", "fill", "handle"],
     "a slim paper slider track, a teal ribbon fill and a brass-stoppered ink handle", "Handle visual 80 px = 48 dp minimum hit; track fill distinguishable by pattern"),
    ("AST-UI-016", "Focus ring", "UI control", "Keyboard and gamepad focus indicator", "UI", "PNG alpha", "256x256 px", "centre; 9-slice border 56 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice", ["default"],
     "a rounded high-contrast #1D5FA8 focus ring with a thin cream companion line", "3:1 against all surfaces; 4 px visible thickness at 1080p; never colour-only because it also changes shape/outer glow"),
    ("AST-UI-017", "Scrollbar", "UI control", "Scroll views in settings, collection and credits", "UI", "PNG alpha", "48x192 px", "top-centre; 9-slice border 20 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice", ["track", "thumb"],
     "a recessed parchment track and a teal stitched thumb with brass end caps", "Thumb 72x96 px minimum hit padding; visible on parchment and dark surfaces"),
    ("AST-UI-018", "Contents Card strip", "UI frame", "Header and backing strip for the four-page Contents Card", "UI", "PNG alpha", "1536x256 px", "centre; 9-slice border 64 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice", ["empty", "active"],
     "a long horizontal parchment contents strip with four recessed page plinths, brass corner clips and a teal bookmark ribbon", "Holds 4 slots at 240x300 px scaled; empty shows four numbered notch marks; active adds gold stitching"),
    ("AST-UI-019", "Quire Stack frame", "UI frame", "Quire Stack tray and top-leaf holder", "UI", "PNG alpha", "384x448 px", "bottom-centre; 9-slice border 48 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice", ["default", "empty"],
     "a shallow wooden and paper leaf tray with a ribbon pull tab and a leaf-shaped recess", "Empty state shows a dashed leaf outline and gentle nudge mark; top leaf and next-two preview fit inside"),
    ("AST-UI-020", "Press tray slot", "UI slot", "Twelve Binding Press tray slots", "UI", "PNG alpha", "192x192 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-2", ["empty", "valid_drop", "occupied"],
     "a square recessed parchment press slot with a stitched teal border and tiny brass corner pins", "Valid-drop state has bright gold outline plus diamond handle; empty vs occupied readable without colour"),
    ("AST-UI-021", "Story Weave frame", "UI slot", "Story Weave page frames", "UI", "PNG alpha", "320x400 px", "centre; 9-slice border 40 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice", ["empty", "filled", "correct", "wrong"],
     "an ornate torn-page window frame with ink filigree corners and a clean paper centre", "All 4 states; correct uses gold ribbons + check seal; wrong uses a soft ink dot + comma wave, not red only; page art safe area 272x352 px"),
    ("AST-UI-022", "Speaker nameplate", "UI frame", "Dialogue nameplate", "UI", "PNG alpha", "384x88 px", "left-centre; 9-slice border 36 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice", ["default"],
     "a small teal ribbon nameplate with cream inset label area and gold edge stitch", "Label fits 24 Latin characters at 26 px plus 30% expansion; min height 48 dp"),
    ("AST-UI-023", "Story Atlas board", "UI frame", "Chapter and book overview backing", "UI", "PNG alpha", "1920x1080 px", "top-left", "Sprite (2D and UI), PPU 100, bilinear, compressed high quality", ["default"],
     "a large parchment story-atlas board with four chapter ribbons, eight pin sockets in two rows, a compass rose and subtle fold creases", "Board leaves safe margins of 120 px for notch; four chapter ribbons and eight sockets match book slots"),
    ("AST-UI-024", "Blank Book pedestal frame", "UI frame", "Storykeeper's Desk popup frame around the Blank Book", "UI", "PNG alpha", "768x768 px", "centre; 9-slice border 64 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice", ["locked", "ready", "open"],
     "a carved wooden desk-top frame with a book cradle, dust motes and a small brass plaque", "Three states change plaque glyph and glow; no baked text; book safe area 400x360 px"),
    ("AST-UI-025", "Section ribbon", "UI display", "Section headers on hub, settings and result screens", "UI", "PNG alpha", "640x112 px", "left-centre; 9-slice border 40 px", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, 9-slice", ["default"],
     "a folded teal ribbon banner with gold end caps and a cream label area", "Label area supports 28 characters at 44 px and 30% expansion"),
    ("AST-UI-026", "Play icon", "UI icon", "Continue / Enter Book icon", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a cream folded-paper play triangle with teal shadow on a transparent ground", "Readable at 32 px; single glyph; no text"),
    ("AST-UI-027", "Settings icon", "UI icon", "Settings entry", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a simple brass gear with a cream centre and teal inner shadow", "Readable at 32 px; single glyph; no text"),
    ("AST-UI-028", "Back icon", "UI icon", "Back / return action", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a cream curved left arrow with a small teal book-fold tail", "Readable at 32 px; mirrored only if RTL is later added; no text"),
    ("AST-UI-029", "Close icon", "UI icon", "Close popup", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a cream stitched X seal with teal outline", "Readable at 32 px; 48 dp hit area; no text"),
    ("AST-UI-030", "Hint icon", "UI icon", "Hint action", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a small glowing amber lightbulb shaped like a paper lantern", "Readable at 32 px; paired with Hint label; no text"),
    ("AST-UI-031", "Undo icon", "UI icon", "Undo action", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a cream curved counter-clockwise arrow wrapping a tiny page", "Readable at 32 px; paired with Undo label where space allows; no text"),
    ("AST-UI-032", "Pause icon", "UI icon", "Pause action", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "two cream rounded vertical bars inside a thin teal paper ring", "Readable at 32 px; 48 dp hit area; no text"),
    ("AST-UI-033", "Home icon", "UI icon", "Return to shop", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a tiny cream shopfront with teal awning and gold door light", "Readable at 32 px; no text"),
    ("AST-UI-034", "Audio icon", "UI icon", "Sound effects toggle", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a cream paper speaker with two teal sound-wave arcs", "Readable at 32 px; no text"),
    ("AST-UI-035", "Music icon", "UI icon", "Music toggle", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a cream paired quaver note wrapped by a teal ribbon", "Readable at 32 px; no text"),
    ("AST-UI-036", "Motion icon", "UI icon", "Reduced-motion toggle", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a cream paper leaf with two short motion arcs and a pause bar", "Readable at 32 px; paired with text label; no text"),
    ("AST-UI-037", "Contrast icon", "UI icon", "High-contrast toggle", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a cream-and-ink split circle with a brass outer ring", "Readable at 32 px; no text"),
    ("AST-UI-038", "Text icon", "UI icon", "Text size control", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a large cream folded letter A form with teal shadow and small up arrow", "Readable at 32 px; icon glyph A is permitted; no other text"),
    ("AST-UI-039", "Captions icon", "UI icon", "Captions toggle", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a cream speech bubble with three small teal caption bars", "Readable at 32 px; no text"),
    ("AST-UI-040", "Haptics icon", "UI icon", "Haptics toggle", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a cream hand silhouette with two small brass vibration arcs", "Readable at 32 px; no text"),
    ("AST-UI-041", "Language icon", "UI icon", "Language selector", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a cream paper globe with teal meridian lines and a tiny brass pin", "Readable at 32 px; no text"),
    ("AST-UI-042", "Collection icon", "UI icon", "Keepsake collection entry", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a small cream keepsake box tied with a teal ribbon and gold clasp", "Readable at 32 px; no text"),
    ("AST-UI-043", "Keepsake icon", "UI icon", "Keepsake note marker", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a folded cream paper note with a gold wax seal and tiny ribbon", "Readable at 32 px; no text"),
    ("AST-UI-044", "Lamplight icon", "UI icon", "Lamplight currency glyph", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a tiny amber lantern with a warm glowing centre and brass frame", "Readable at 32 px; no text"),
    ("AST-UI-045", "Lock icon", "UI icon", "Locked book and room marker", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a brass padlock with an ink keyhole and cream highlight", "Readable at 32 px; no text"),
    ("AST-UI-046", "Check icon", "UI icon", "Completion and confirmation mark", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a rounded cream check mark with teal shadow and gold halo", "Readable at 32 px; no text"),
    ("AST-UI-047", "Star marker", "UI icon", "Small star marker for UI lists", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a small folded gold star with cream highlight and teal outline", "Readable at 24 px; distinct from AST-UI-013 by size/use; no text"),
    ("AST-UI-048", "Book icon", "UI icon", "Book and chapter marker", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a small open cream book with teal cover and gold ribbon bookmark", "Readable at 32 px; no text"),
    ("AST-UI-049", "Reading Room eye icon", "UI icon", "Preview / view world control", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a cream stylised eye inside a teal paper frame with a gold iris", "Readable at 32 px; not tied to colour-only state; no text"),
    ("AST-UI-050", "Rewind icon", "UI icon", "Rewind one step in Press Jam", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a cream double counter-clockwise arrow with a small page fold", "Readable at 32 px; no text"),
    ("AST-UI-051", "Shelve icon", "UI icon", "Shelve leaf action", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a cream downward arrow over a small paper stack with teal band", "Readable at 32 px; no text"),
    ("AST-UI-052", "Quill icon", "UI icon", "Edit / final line marker", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a cream quill feather with a gold nib and teal ink swirl", "Readable at 32 px; no text"),
    ("AST-UI-053", "Shelf icon", "UI icon", "Shelf / collection marker", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a small wooden shelf with three cream book spines and a brass bracket", "Readable at 32 px; no text"),
    ("AST-UI-054", "Sound-off icon", "UI icon", "Muted audio state", "UI", "PNG alpha", "128x128 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-3", ["default"], "a cream paper speaker with a soft teal slash across it", "Readable at 32 px; paired with On/Off text; no text"),
    ("AST-UI-055", "Silence tear marker", "UI marker", "World hotspot marker for each Silence tear", "UI", "PNG alpha", "256x256 px", "bottom-centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-4", ["idle", "active", "restored"],
     "a floating paper tear-shaped rune with soft glowing edge and tiny ink wisps", "Idle is soft outline, active has gold diamond above, restored is a solid gold stitch seal; shape differs by state; no text"),
    ("AST-UI-056", "Interact marker", "UI marker", "Context prompt marker for tears and keepsakes", "UI", "PNG alpha", "160x160 px", "bottom-centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-4", ["default", "pressed"],
     "a small round cream prompt medallion with a pointing hand silhouette and teal ring", "Visible at 48 dp; pressed shrinks 10%; no text"),
    ("AST-UI-057", "Tutorial hand", "UI marker", "Tutorial tap and drag pointer", "UI", "PNG alpha", "192x192 px", "tip at top-centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-4", ["tap", "drag"],
     "a soft cream paper-glove hand with a teal cuff and gold fingertip glow", "Tap ring and drag trail differ by shape; reduced-motion version is static; no text"),
    ("AST-UI-058", "Path arrow", "UI marker", "Point-to-walk path arrow", "UI", "PNG alpha", "128x128 px", "bottom-centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-4", ["loop"],
     "a soft gold chevron arrow with cream highlight and teal shadow", "Readable on all 8 world palettes; static under reduced motion; no text"),
    ("AST-UI-059", "Dialogue advance marker", "UI marker", "Dialogue advance indicator", "UI", "PNG alpha", "96x96 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-4", ["default", "pressed"],
     "a small gold folded-page chevron pointing down with cream edge", "Bobs under normal motion, static under reduced motion; 48 dp hit; no text"),
    ("AST-UI-060", "Game logo wordmark", "UI logo", "Title and store wordmark", "UI", "PNG alpha", "1536x512 px", "centre", "Sprite (2D and UI), PPU 100, bilinear, uncompressed", ["default"],
     "a hand-lettered storybook wordmark reading exactly 'Bookstore Merge' in cream-and-gold serif letters with a small teal book and ink swirl, subtitle 'The Library of Unwritten Worlds' in ink on a cream ribbon", "Exact spelling 'Bookstore Merge' and subtitle 'The Library of Unwritten Worlds'; no misspelling; transparent background; readable at 512 px wide"),
]

UI_BY_ID: dict[str, dict] = {}
for uid, name, cat, purpose, rep, fmt, size, pivot, imp, variants, subject, acceptance in UI_DEFS:
    add_asset(uid, name, cat, purpose, rep, fmt, size, pivot, imp, variants, subject, acceptance)
    UI_BY_ID[uid] = ASSETS[-1]

UI_STATE_LABELS = {
    "default": "default", "pressed": "pressed", "disabled": "disabled", "focused": "focused keyboard-focus",
    "selected": "selected", "on": "on", "off": "off", "locked": "locked", "available": "available",
    "restoring": "partly restored", "restored": "restored", "empty": "empty", "filled": "filled",
    "valid": "valid target", "invalid": "mismatch", "compact": "compact", "track": "empty track", "fill": "filled portion",
    "active": "active", "valid_drop": "valid drop target", "occupied": "occupied", "correct": "correct",
    "wrong": "not yet", "ready": "ready", "open": "open", "idle": "idle", "restored ": "restored",
}
UI_STATE_MODIFIER = {
    "pressed": "pressed state: face translated 8 px down, shadow reduced to 2 px, highlight dimmed, colour #245650",
    "disabled": "disabled state: desaturated warm grey #9B9484, 55% opacity, no glow, flat 2 px lip",
    "focused": "focused state: same face plus a 4 px #1D5FA8 focus ring and 2 px cream inner line around the outside",
    "selected": "selected state: raised 4 px, gold underline bar and teal ribbon knot; a small check seal at the top-right",
    "on": "on state: knob on the right, track filled #2F6F6A, gold check glyph on the knob",
    "off": "off state: knob on the left, track parchment #E8D3AA, small ink dash glyph on the knob",
    "locked": "locked state: muted parchment, a brass padlock medallion and a stitched closed ribbon; no cover art",
    "available": "available state: clean teal edge glow and a small open-book corner fold; unlocked medallion",
    "restoring": "partly restored state: half-coloured edge ribbon and a small 1-of-3 notch medallion",
    "restored": "restored state: warm gold rim, three small star notches and a full-colour cover window",
    "empty": "empty state: dashed inner guide line and a small plus-shaped stitch mark",
    "filled": "filled state: page artwork seated inside, top-right folded corner and a small gold tack",
    "valid": "valid target state: bright gold outline plus four small diamond handles at the corners",
    "invalid": "mismatch state: soft ink dot and two small comma-shaped wobble marks, never harsh red-only",
    "compact": "compact state: shorter 560 px-high version of the same frame with the same border language",
    "fill": "filled portion: 60% length shown, teal-to-gold gradient with diagonal weave pattern for non-colour distinction",
    "track": "empty track: recessed parchment channel with stitched edges and no fill",
    "active": "active state: gold stitching along the top edge and a small raised bookmark tab",
    "valid_drop": "valid drop state: bright gold outer outline plus four diamond corner handles and a soft inner glow",
    "occupied": "occupied state: darker recessed paper shadow and a small occupied tick at the bottom-right",
    "correct": "correct state: gold ribbon corners, a round check seal at the bottom centre and warm inner glow",
    "wrong": "not-yet state: a small ink dot at the top centre and soft wavy lower edge, no red-only signal",
    "ready": "ready state: plaque glow turns gold, a small star seal appears, book silhouette has warm rim light",
    "open": "open state: book cradle glows warm gold, dust motes and a tiny dawn-light beam; plaque shows an open-book seal",
    "idle": "idle state: soft pale outline, low glow and two ink wisps",
    "active": "active state: gold outline, a floating diamond above the tear and three brighter wisps",
    "restored": "restored state: solid gold stitch seal shaped like an open book; no wisps",
}

# ---- Hub assets -----------------------------------------------------------
HUB_DEFS = [
    ("AST-HUB-001", "Bookshop hub — far layer", "The Margnalia back-street window and night sky", "Far parallax layer, sorting -300, parallax 0.15", "1920x1080 px", "opaque PNG", "a tall bookshop window at night showing a quiet cobbled street, warm street lamps, distant rooftops and soft rain, no characters, leaving the central window area clear for the mid layer"),
    ("AST-HUB-002", "Bookshop hub — mid layer", "Shelves and back wall of the shop", "Mid parallax layer, sorting -200, parallax 0.40", "1920x1080 px", "opaque PNG", "floor-to-ceiling wooden bookshelves packed with muted book spines, a rolling ladder, hanging paper stars, faded patches where restored rooms will sit and eight empty shelf sockets in a row on the right"),
    ("AST-HUB-003", "Bookshop hub — near layer", "Counter, Binding Press and room anchors", "Near gameplay layer, sorting -100, parallax 0.80", "1920x1080 px", "opaque PNG", "the shop floor with a wooden counter, the Binding Press at left, a rug, five faded room anchor areas, a shop door and the pedestal for the Blank Book at centre-right, open floor lane across the middle"),
    ("AST-HUB-004", "Bookshop hub — foreground layer", "Hanging lamp, dust motes and window frame", "Foreground parallax layer, sorting +100, parallax 1.20", "1920x1080 px", "transparent PNG", "a warm brass pendant lamp, dust motes, trailing ivy and dark window-frame edges around the corners, leaving the centre and lower action area open"),
    ("AST-HUB-005", "Bindery Press Nook restored", "Room restoration overlay RMS-01", "Hub overlay, anchor press corner", "768x512 px", "transparent PNG", "a neat bindery nook with brass rollers, a ribbon spool rack, sorted leaf trays and a small warm lamp"),
    ("AST-HUB-006", "Reading Corner restored", "Room restoration overlay RMS-02", "Hub overlay, anchor left floor", "768x640 px", "transparent PNG", "a wingback chair in rust velvet with a patched blanket, a round rug, a floor lamp casting warm light and a small stack of books"),
    ("AST-HUB-007", "Story Atlas Wall restored", "Room restoration overlay RMS-03", "Hub overlay, anchor back wall", "768x512 px", "transparent PNG", "a large framed wall map with four chapter ribbons and eight brass book pins, tiny paper route lines and a small compass rose"),
    ("AST-HUB-008", "Window Seat restored", "Room restoration overlay RMS-04", "Hub overlay, anchor window", "896x640 px", "transparent PNG", "a cushioned window seat with teal pillows, heavy cream curtains, a folded blanket and a small tea cup on the sill"),
    ("AST-HUB-009", "Storykeeper's Desk restored", "Room restoration overlay RMS-05", "Hub overlay, anchor centre-right", "896x640 px", "transparent PNG", "a carved wooden writing desk with a book cradle, brass inkwell, quill stand, stacked notebooks and a warm desk lamp"),
    ("AST-HUB-010", "The Blank Book", "The blank book on its pedestal", "Hub prop for the central mystery and Storykeeper's Desk", "512x512 px", "transparent PNG", "a thick ivory blank book with cream page edges, a faint gold question-mark-like flourish on the cover, a small teal ribbon and a soft glow, resting on a low wooden book cradle, no legible text"),
    ("AST-HUB-011", "Bookshelf wall with eight sockets", "Display shelf for restored covers and trinkets", "Hub bookcase near layer; eight cover sockets and four trinket plinths", "1536x640 px", "transparent PNG", "a wide dark-wood bookshelf with eight evenly spaced empty cover sockets, brass label holders and four small trinket plinths along the top, warm edge light"),
]
for aid, name, purpose, extra, size, fmt, subject in HUB_DEFS:
    order = "sortingOrders: -300 far, -200 mid, -100 near, +100 foreground; parallax factors 0.15/0.40/0.80/1.20" if "layer" in name else "overlay above near layer, below UI"
    add_asset(aid, name, "Hub background" if "layer" in name else "Hub prop", purpose, "rendered_sprite", fmt, size,
              "centre-bottom" if "layer" not in name else "bottom-left", f"PPU 100, bilinear, uncompressed high quality, no mipmaps; {order}; {extra}",
              ["default"], subject, f"Dimensions {size}; opacity rule {fmt}; matches hub palette and top-left 45-degree light; reads as one shop from far to foreground")

# ---- World assets (8 x 5 = 40) -------------------------------------------
WORLD_ASSET_IDS: dict[str, dict[str, str]] = {}
for wi, w in enumerate(WORLDS, start=1):
    base = (wi - 1) * 5
    layer_rows = [
        ("far", base + 1, "far background layer", -300, 0.15, "opaque"),
        ("mid", base + 2, "mid background layer", -200, 0.40, "opaque"),
        ("near", base + 3, "near gameplay stage layer", -100, 0.80, "opaque"),
        ("foreground", base + 4, "foreground parallax layer", 100, 1.20, "transparent"),
        ("restored", base + 5, "restored landmark overlay", 50, 1.00, "transparent"),
    ]
    WORLD_ASSET_IDS[w["id"]] = {}
    for layer, num, layer_name, order, para, opacity in layer_rows:
        aid = f"AST-WORLD-{num:03d}"
        WORLD_ASSET_IDS[w["id"]][layer] = aid
        if layer == "restored":
            name = f"{w['name']} — restored landmark overlay"
            purpose = f"Restored overlay for {w['id']} shown after the Heart Page"
            subject = w["restored"]
            extra = "Overlay anchored bottom-centre at 1.0 parallax; appears above near layer and below UI; transparent background"
            acceptance = "Transparent background; overlay aligns with near layer lane; uses only restored palette and warm light; reads instantly at 50% size"
            imp = "PPU 100, bilinear, uncompressed high quality, no mipmaps; sorting 50; overlay anchor bottom-centre"
            representation = "sprite"
        else:
            name = f"{w['name']} — {layer} layer"
            purpose = f"{layer.capitalize()} parallax layer for {w['id']}"
            subject = w[layer]
            extra = f"Sorting {order}; parallax {para:.2f}; {'no transparent background' if opacity == 'opaque' else 'transparent PNG with open centre for gameplay'}"
            acceptance = f"Exactly {layer} depth role; parallax {para:.2f}; no characters, UI or text; centre lane clear" + ("" if opacity == "opaque" else "; transparent edge coverage under 30% of canvas")
            imp = f"PPU 100, bilinear, uncompressed high quality, no mipmaps; sorting {order}; {layer} parallax {para:.2f}"
            representation = "rendered_sprite" if layer in {"mid", "near", "restored"} else "sprite"
        add_asset(aid, name, "World background" if layer != "restored" else "World overlay", purpose, representation, "PNG",
                  "1920x1080 px" if layer != "restored" else "960x720 px", "bottom-left" if layer != "restored" else "centre-bottom",
                  imp, ["default"], subject, acceptance, prompt_extra=f"World palette: {w['palette']}. {extra}")

# ---- Character portraits (12) --------------------------------------------
CHARACTERS = [
    ("CH-01", "Noah", "AST-CHAR-001", "11-year-old Storykeeper apprentice with tousled chestnut hair, warm light skin, mustard scarf, teal satchel strap, rolled cream shirt sleeves, kind brown eyes, a small ink smudge on one cheek", "earnest half-smile, looking slightly up toward a book"),
    ("CH-02", "Scribble", "AST-CHAR-002", "palm-sized indigo ink-blot companion with two gold eyes, a comma-shaped curled tail, paper-white edge highlight, tiny ink freckles and a small cream paper collar", "bright open-mouth grin, tail looping"),
    ("CH-03", "Grandma Mara", "AST-CHAR-003", "warm 60s woman with silver-streaked dark hair in a loose bun, round brass glasses, rust cardigan, cream blouse, ink-stained fingertips, gentle laugh lines", "knowing, kind smile; one eyebrow slightly raised"),
    ("CH-04", "Captain Wren Marlow", "AST-CHAR-004", "sea captain in her 30s with sun-weathered brown skin, curly dark hair tied back, navy coat with brass buttons, red scarf, a brass compass at her collar, steady dark eyes", "dry half-smile, arms folded, chin lifted"),
    ("CH-05", "Mr. Fenwick Quill", "AST-CHAR-005", "tall courteous editor in his 50s, neat grey coat, raven-feather collar, ink-black gloves, a red editor's pen held like a wand, tired gentle eyes, tidy silver hair", "sorrowful, polite closed-mouth smile"),
    ("CH-06", "Tock", "AST-CHAR-006", "small brass clockwork sparrow with a wind-up key on its back, one blue glass wing, a cream paper chest, brass rivets and bright round eyes", "curious head tilt, one wing lifted"),
    ("CH-07", "Lumi", "AST-CHAR-007", "young lantern-keeper around 10 with warm brown skin, short curly hair, a yellow hooded cape with star stitching, star freckles and an unlit brass lantern held close", "sleepy but hopeful smile"),
    ("CH-08", "Orin", "AST-CHAR-008", "orchard boy around 11 with olive skin, tousled dark hair, a leaf crown, moss-green apron over a cream shirt, a branch flute tucked behind one ear", "quiet, brave smile with eyes a little sad"),
    ("CH-09", "Vale", "AST-CHAR-009", "glass-city courier in their 20s with cropped silver hair, light brown skin, amber visor pushed up, teal uniform with gold piping and a clear satchel of glass letters", "determined, softened expression"),
    ("CH-10", "Nima", "AST-CHAR-010", "night-market name-mender in her 40s with deep brown skin, plum headscarf with gold thread, round spectacles, brass name-tag necklaces and a rose-and-teal shawl", "proud, warm smile; hand over heart"),
    ("CH-11", "The Stray", "AST-CHAR-011", "patchwork figure made from six storybook scraps, mismatched sleeves, stitched button eyes, a small crooked paper crown, teal-and-coral patches and a cream paper heart sewn on", "shy, hopeful smile; fingers touching the paper heart"),
    ("CH-12", "The First Line", "AST-CHAR-012", "slender luminous figure drawn from a single flowing gold ink line, blank cream paper face with two gentle dot eyes, soft dawn glow, ribbon-like ink hands", "serene, encouraging expression; one hand extended"),
]
for cid, name, aid, desc, expr in CHARACTERS:
    add_asset(aid, f"{name} — dialogue portrait", "Character portrait", f"Dialogue portrait for {cid} {name}", "rendered_sprite", "PNG alpha", "512x512 px", "centre",
              "Sprite (2D and UI), PPU 100, bilinear, uncompressed, atlas UI-5", ["default"],
              f"upper-body portrait of {name}: {desc}; expression: {expr}; 3/4 view facing slightly right, clean shoulders-up silhouette, warm rim light from top-left, soft teal-and-cream background arc",
              "Identity matches the character description; head and eyes readable at 128 px; transparent outside shoulders and background arc; no text")

# ---- Object assets --------------------------------------------------------
BOOKS = BOOKS["books"]
PAGE_CARDS: list[tuple[str, str, str]] = []  # asset_id, page_id, book_id

# 001-004 base tools, 005 page back, 006-037 page cards, 038-046 covers, 047-054 notes, 055-058 trinkets, 059-061 props
add_asset("AST-OBJ-001", "Loose Leaf — tier 1", "Bindery object", "Base tier-1 leaf; thread colour and glyph overlaid at runtime", "sprite", "PNG alpha", "160x160 px", "centre",
          "Sprite 2D, PPU 100, bilinear, uncompressed, atlas GP-1", ["tier1"],
          "a single loose cream parchment leaf with softly torn edge, a blank round thread medallion embossed in the upper-left, one brass tier notch at the bottom and a thin teal inner line",
          "One notch clearly visible at 48 px; medallion area left blank for a runtime glyph overlay; no text")
add_asset("AST-OBJ-002", "Loose Leaf — tier 2", "Bindery object", "Merged tier-2 leaf", "sprite", "PNG alpha", "160x160 px", "centre",
          "Sprite 2D, PPU 100, bilinear, uncompressed, atlas GP-1", ["tier2"],
          "a thicker merged cream parchment leaf with a doubled gold edge, a blank round thread medallion, two brass tier notches at the bottom and a small teal ribbon corner",
          "Two distinct notches plus doubled edge; medallion blank; no text")
add_asset("AST-OBJ-003", "Loose Leaf — tier 3", "Bindery object", "Merged tier-3 leaf", "sprite", "PNG alpha", "160x160 px", "centre",
          "Sprite 2D, PPU 100, bilinear, uncompressed, atlas GP-1", ["tier3"],
          "a luminous tier-3 cream parchment leaf with a gold filigree border, a blank round thread medallion, three brass tier notches and a small folded top-right corner",
          "Three distinct notches plus gold filigree; medallion blank; no text")
glyph_names = []
for w in BOOKS:
    for t in w["threads"]:
        if t["glyph"] not in glyph_names:
            glyph_names.append(t["glyph"])
add_asset("AST-OBJ-004", "Thread glyph atlas", "Bindery glyphs", "29 thread glyphs overlaid on leaves, cards and Weave frames", "sprite", "PNG alpha", "1024x512 px; 8 columns x 4 rows of 128x128 cells", "top-left",
          "Sprite 2D, PPU 100, bilinear, uncompressed, no atlas packing (atlas source)", [f"{len(glyph_names)} glyphs: " + ", ".join(glyph_names)],
          f"a sprite atlas of exactly {len(glyph_names)} separate cream-and-ink thread glyph icons on transparent cells, one per cell, in this row-major order: {', '.join(glyph_names)}; each glyph is a simple bold pictogram stamped on a small round parchment seal with teal and gold accents, consistent 4 px ink outline",
          f"Exactly {len(glyph_names)} glyphs in the listed row-major order; each glyph readable at 40 px; transparent cell background; no labels or words; cell padding 12 px")
add_asset("AST-OBJ-005", "Blank page back", "Story page", "Backing card for all Story Page cards and Weave frames", "sprite", "PNG alpha", "256x320 px", "centre",
          "Sprite 2D, PPU 100, bilinear, uncompressed, atlas GP-2", ["default"],
          "a blank cream story-page card with deckled left edge, a faint teal stitched border, a small brass page corner and a soft inner shadow, no illustration",
          "Blank illustration area 208x208 px; no text; one fold detail at top-right")
for bi, b in enumerate(BOOKS):
    w = WORLD_BY_ID[b["world"]]
    for pi, p in enumerate(b["pages"]):
        num = 6 + bi * 4 + pi
        aid = f"AST-OBJ-{num:03d}"
        PAGE_CARDS.append((aid, p["id"], b["id"]))
        subject = (
            f"a story-page card illustration for '{p['name']}' from the world of {b['title']}: a torn-edge cream page with a single iconic scene of {w['name']} "
            f"showing a visual motif for '{p['name']}' ({w['short']} world), a small {p['thread'].lower()} thread seal in the upper-left, {p['tier']} brass notch pips at the bottom, "
            f"warm gold light and a clean reading silhouette; no text"
        )
        add_asset(aid, f"Story page — {p['name']}", "Story page", f"Page card for {p['id']} in {b['id']}", "sprite", "PNG alpha", "256x320 px", "centre",
                  "Sprite 2D, PPU 100, bilinear, uncompressed, atlas GP-2", ["default"], subject,
                  f"Matches {p['id']} ({p['thread']} tier {p['tier']}); unmistakable motif at 96 px; no text; palette anchored to {w['palette']}")
COVER_BASE = 38
for bi, b in enumerate(BOOKS):
    w = WORLD_BY_ID[b["world"]]
    aid = f"AST-OBJ-{COVER_BASE + bi:03d}"
    add_asset(aid, f"Book cover — {b['title']}", "Book cover", f"Restored cover for {b['id']} on the hub shelf", "sprite", "PNG alpha", "320x448 px", "centre",
              "Sprite 2D, PPU 100, bilinear, uncompressed, atlas GP-3", ["default"],
              f"a closed storybook cover for {b['title']}: {w['palette']} cloth-and-leather binding, brass corner mounts, a central embossed emblem of {w['short']} world ({w['far'].split(',')[0]}), a teal ribbon bookmark and warm paper edges; no lettering",
              f"Cover emblem matches {b['world']}; no text; readable as a distinct book at 80 px wide")
add_asset(f"AST-OBJ-{COVER_BASE + 8:03d}", "Book cover — The Blank Book", "Book cover", "The blank book cover", "sprite", "PNG alpha", "320x448 px", "centre",
          "Sprite 2D, PPU 100, bilinear, uncompressed, atlas GP-3", ["default"],
          "a closed ivory blank book with unmarked cream cover, a faint gold question-mark-like flourish, teal ribbon, brass corner studs and a soft dawn glow; no legible text",
          "Clearly the blank book; no legible text; readable at 80 px wide")
for wi, w in enumerate(WORLDS):
    aid = f"AST-OBJ-{47 + wi:03d}"
    add_asset(aid, f"Keepsake Note — {w['name']}", "Keepsake", f"Collectible note KEEP-{wi + 1:02d} from {w['id']}", "sprite", "PNG alpha", "192x192 px", "centre",
              "Sprite 2D, PPU 100, bilinear, uncompressed, atlas GP-4", ["default"],
              f"a folded keepsake note from {w['name']}: {w['palette']} paper, a tiny {w['short']} emblem pressed in gold wax, a teal ribbon and soft sparkle edges; no legible text",
              f"Distinct emblem for {w['id']}; readable at 48 px; no legible text")
trinkets = [("Brass Compass", "a small brass compass with a teal needle and cream dial face, warm highlight, no letters"),
            ("Paper Sparrow", "a folded cream origami sparrow with brass-edged wings and a tiny blue glass bead eye"),
            ("Dream Lantern", "a tiny round dream lantern with gold frame, amber inner glow, a paper star inside and two plum tassels"),
            ("Margin Door Charm", "a miniature patchwork door charm in teal, coral and parchment with a tiny brass knob and paper hinge")]
for ti, (tname, desc) in enumerate(trinkets):
    aid = f"AST-OBJ-{55 + ti:03d}"
    add_asset(aid, f"Shelf trinket — {tname}", "Shelf trinket", f"TRK-{ti + 1:02d} cosmetic shelf trinket", "sprite", "PNG alpha", "192x192 px", "centre",
              "Sprite 2D, PPU 100, bilinear, uncompressed, atlas GP-4", ["default"], desc,
              "Matches trinket name; reads at 48 px; no text")
add_asset("AST-OBJ-059", "Quire Stack top leaf", "Bindery object", "Face-up top leaf and two dimmed preview leaves on the Quire Stack", "sprite", "PNG alpha", "256x160 px", "top-centre",
          "Sprite 2D, PPU 100, bilinear, uncompressed, atlas GP-1", ["default"],
          "a neat stack of three face-up cream parchment leaves fanned downward, blank round medallions, teal ribbon pull tab and soft shadow; the top leaf is brightest, the next two are dimmed",
          "Top leaf clearly brightest; blank medallions; no text")
add_asset("AST-OBJ-060", "Brass page stamp", "Bindery prop", "Decorative press stamp used on binding payoff", "sprite", "PNG alpha", "160x160 px", "bottom-centre",
          "Sprite 2D, PPU 100, bilinear, uncompressed, atlas GP-1", ["default"],
          "a small ornate brass bookbinder's stamp with a teal wooden handle, a tiny open-book seal on the base and a gold glint",
          "Reads at 48 px; no letters; distinct from icons")
add_asset("AST-OBJ-061", "Heart Page pedestal", "World prop", "Pedestal holding the final Heart Page in every world", "sprite", "PNG alpha", "256x320 px", "bottom-centre",
          "Sprite 2D, PPU 100, bilinear, uncompressed, atlas GP-5", ["default"],
          "a low carved stone-and-wood pedestal with a glowing open page hovering above it, gold edge light, tiny floating dust motes and a soft teal shadow",
          "The hovering page is the brightest point; transparent background; reads at 64 px; no text")

# ---- VFX assets (12) ------------------------------------------------------
VFX = [
    ("AST-VFX-001", "Merge spark", "Small four-point gold-and-cream paper sparkle cluster for a legal merge", "80x80 px", "four folded-paper sparkles in warm gold #F7D774 and cream, tiny teal dust dots, transparent"),
    ("AST-VFX-002", "Bind ribbon", "Curling teal-and-gold ribbon burst for binding a page", "160x160 px", "a short curling teal #2F6F6A ribbon with gold #D9A441 stitched edge and a small paper-page confetti pair, transparent"),
    ("AST-VFX-003", "Tear shard", "Soft paper shards for cutting open a Silence tear", "192x192 px", "seven soft torn-paper shards in cream and pale teal with ink-blue edges drifting outward in a loose ring, transparent"),
    ("AST-VFX-004", "Heal wash", "Radial warm recolour wash used behind world restoration", "512x512 px", "a soft radial cream-to-gold watercolour wash with teal outer feathered ring and tiny paper fibres, no hard edge, transparent corners"),
    ("AST-VFX-005", "Combo step 1 particle", "Reward-hit step 1 paper mote cluster", "96x96 px", "a small cluster of pale gold #F7D774 folded-paper motes and one teal stitch sparkle, transparent"),
    ("AST-VFX-006", "Combo step 2 particle", "Reward-hit step 2 amber ribbon chevrons", "96x96 px", "three small amber #F5B84B paper chevrons and warm cream sparkles, transparent"),
    ("AST-VFX-007", "Combo step 3 particle", "Reward-hit step 3 orange petal burst", "128x128 px", "six folded orange #F08F45 paper petals around a coral centre with cream edge highlights, transparent"),
    ("AST-VFX-008", "Combo step 4 particle", "Reward-hit step 4 coral sunburst", "128x128 px", "a coral #E7684B paper sunburst with eight rounded rays, rose #D9496B inner ring and pale cream core, transparent"),
    ("AST-VFX-009", "Combo step 5 particle", "Reward-hit step 5 rose and violet snowflake burst", "160x160 px", "a rose #D9496B and violet #B35CFF folded-paper snowflake burst with soft gold tips and cream centre, transparent"),
    ("AST-VFX-010", "Combo step 6 particle", "Reward-hit step 6 violet-gold storybook starburst", "192x192 px", "a radiant violet #B35CFF and bright gold folded-paper starburst with cream inner star, small teal and rose motes and a soft halo, transparent"),
    ("AST-VFX-011", "Keepsake glimmer", "Small warm glint for the hidden Keepsake Note", "96x96 px", "a small three-star gold glint with one teal ribbon curl and soft warm halo, transparent"),
    ("AST-VFX-012", "Star burst", "Confetti and star burst for book restoration and perfect binding", "256x256 px", "a bursting ring of cream paper stars, teal and coral confetti rectangles and gold ribbon curls, transparent centre for overlay"),
]
for aid, name, purpose, size, subject in VFX:
    add_asset(aid, name, "VFX sprite", purpose, "vfx", "PNG alpha", size, "centre", "Sprite 2D, PPU 100, bilinear, uncompressed, atlas VFX-1, no mipmaps", ["default"],
              subject, f"Dimensions {size}; transparent background; crisp at 50% scale; no text; reserved reward colours only where named")

# ---- Store art (10) -------------------------------------------------------
STORE = [
    ("AST-STORE-001", "App icon", "1024x1024 px", "opaque PNG", "a square app icon with rounded-corner safe area: an open glowing storybook whose pages rise into a tiny 2.5D storybook world, warm gold lamp light, deep teal background, strong silhouette, no text, no transparency"),
    ("AST-STORE-002", "Android adaptive icon foreground", "432x432 px", "PNG alpha", "a transparent foreground layer with an open cream book and rising gold storybook world inside the central 66% safe zone, deep teal shadow accents, no background fill, no text"),
    ("AST-STORE-003", "Google Play feature graphic", "1024x500 px", "opaque PNG", "a wide feature graphic: Noah and Scribble opening a glowing book at left, a pop-up miniature world of pirate cove, clocktower and storybook castle unfolding to the right, warm shop interior, dark teal negative space on the left for later wordmark overlay, no text"),
    ("AST-STORE-004", "Steam header capsule", "920x430 px", "opaque PNG", "a wide store capsule: the candlelit bookshop at dusk with a glowing book doorway spilling miniature world layers across the lower right, Noah small at the threshold, Scribble as a bright ink accent, clear left-side space for later wordmark, no text"),
    ("AST-STORE-005", "Steam small capsule", "462x174 px", "opaque PNG", "a compact capsule focused on an open glowing book with a tiny paper world rising from its pages and a teal bookshop silhouette behind, strong simple shape, clear left space for later wordmark, no text"),
    ("AST-STORE-006", "Steam main capsule", "1232x706 px", "opaque PNG", "a large capsule with the bookshop interior in warm candlelight, eight coloured book spines on a shelf, a central glowing doorway into a miniature 2.5D world, Noah and Scribble seen from behind at the threshold, clear left space for later wordmark, no text"),
    ("AST-STORE-007", "Steam vertical capsule", "748x896 px", "opaque PNG", "a tall capsule of a glowing open book with layered paper worlds rising like pop-up stage flats against a deep teal bookshop background, Noah and Scribble small at the base, clear upper area for later wordmark, no text"),
    ("AST-STORE-008", "Steam library capsule", "600x900 px", "opaque PNG", "a portrait library capsule: an open book at the lower third with a stacked paper diorama of eight tiny worlds rising above it, warm gold glow, deep teal bookshop silhouette, clear top space for later wordmark, no text"),
    ("AST-STORE-009", "Steam library hero", "3840x1240 px", "opaque PNG", "an ultra-wide library hero: a panoramic candlelit bookshop with shelves left and right, a central open book doorway revealing a layered paper world, warm window light, subtle steam-like paper fibres, large clean centre-left sky area for later wordmark, no text, no characters in the text area"),
    ("AST-STORE-010", "Press key art", "1920x1080 px", "opaque PNG", "a 16:9 press key art: Noah standing before a giant open book whose pop-up pages become a panorama of the eight storybook worlds, Scribble glowing beside him, the bookshop shelves framing the edges, warm gold against deep teal, no text"),
]
for aid, name, size, fmt, subject in STORE:
    add_asset(aid, name, "Store art", "Store and launch artwork; wordmark composited from AST-UI-060", "other", fmt, size, "centre",
              "PNG, sRGB, export at exact dimensions; keep layered source", ["default"], subject,
              f"Exact dimensions {size}; no baked lettering; wordmark safe space preserved where specified; uses candlelit papercraft palette; no existing IP")

ASSET_BY_ID = {x["asset_id"]: x for x in ASSETS}

# ---------------------------------------------------------------------------
# Animation specification
# ---------------------------------------------------------------------------
ANIMS: list[dict] = []


def add_anim(anim_id, target, trigger, description, duration_ms, easing, loop, layers, interrupt, reduced, sound, haptic, priority, generated=False, sheet_spec=""):
    ANIMS.append({
        "id": anim_id, "target": target, "trigger": trigger, "description": description, "duration_ms": duration_ms,
        "easing": easing, "loop": loop, "layers": layers, "interrupt": interrupt, "reduced": reduced,
        "sound": sound, "haptic": haptic, "priority": priority, "generated": generated, "sheet_spec": sheet_spec,
    })


# Screens and transitions
SCR_ANIMS = [
    ("ANM-SCR-001", "Splash / Boot", "Boot begins", "Cream page turns away to reveal the ink bookshop silhouette; logo wordmark fades up", 900, "ease-out", False, "UI + particle", "Skipped on tap; jumps to end state", "Static cream card with logo and loading text", "SFX-UI-012", "N/A", "P1"),
    ("ANM-SCR-002", "Screen fade", "Any full-screen transition", "Warm ink-blue curtain fade covers the scene", 250, "ease-in-out", False, "UI", "Cannot be interrupted; always completes", "80 ms opacity crossfade only", "N/A", "N/A", "P1"),
    ("ANM-SCR-003", "Hub arrival", "Hub scene becomes active", "Soft iris opens from the shop door; restored shelf cards settle", 500, "ease-out", False, "UI + camera", "Tap skips to final frame", "Instant reveal; no iris", "SFX-UI-005", "N/A", "P2"),
    ("ANM-SCR-004", "Popup in", "Popup pushed", "Parchment popup lifts from 96% scale with shadow growing to elevation 2", 180, "ease-out back 1.05", False, "UI", "Reverse from current pose on Back", "Appears at full scale with no overshoot", "SFX-UI-005", "N/A", "P1"),
    ("ANM-SCR-005", "Popup out", "Popup popped", "Popup settles down and fades while parent regains input", 140, "ease-in", False, "UI", "Cannot be interrupted; input blocked until end", "Instant disappearance", "SFX-UI-006", "N/A", "P1"),
    ("ANM-SCR-006", "Page curtain", "Enter a book world or return to hub", "Book pages sweep across screen like a turning leaf, revealing the next scene", 400, "ease-in-out", False, "UI + particle", "Skipped on tap to final frame", "120 ms fade to paper colour", "SFX-UI-012", "N/A", "P1"),
]
for row in SCR_ANIMS:
    add_anim(*row)

UI_ANIMS = [
    ("ANM-UI-001", "All buttons", "Idle on screen", "1% scale breathing and slow glint sweep across the bevel every 1.8 s", 1800, "sine", True, "UI", "Stops at neutral on press or hide", "No idle motion; static button", "N/A", "N/A", "P3"),
    ("ANM-UI-002", "Pointer buttons", "Hover (web/desktop pointer)", "4% highlight lift and bevel rim brightens", 120, "ease-out", False, "UI", "Press cancels hover lift", "No hover lift; brightness only", "SFX-UI-001", "N/A", "P3"),
    ("ANM-UI-003", "Focused control", "Keyboard/gamepad focus enters", "Focus ring draws clockwise in 1200 ms loop with 2 px outer pulse", 1200, "linear", True, "UI", "Stops on focus leave", "Static 4 px focus ring, no pulse", "N/A", "N/A", "P1"),
    ("ANM-UI-004", "Primary/secondary/icon button", "Press down", "Button face translates down 8 px (primary/secondary) or 6 px (icon); shadow shrinks to 2 px", 70, "ease-out", False, "UI", "Release begins spring immediately", "Instant colour darken to pressed token; no travel", "SFX-UI-001", "HAP-001 light tap", "P1"),
    ("ANM-UI-005", "Primary/secondary/icon button", "Release", "Face springs back with 4% overshoot over 180 ms; highlight returns", 180, "ease-out back 1.04", False, "UI", "New press cancels and restarts from current y", "Instant return to default sprite", "N/A", "N/A", "P1"),
    ("ANM-UI-006", "Disabled control", "Disabled state", "Button settles 4 px lower, highlight dims, no glow", 100, "ease-out", False, "UI", "Immediate on state change", "Static disabled sprite", "N/A", "N/A", "P2"),
    ("ANM-UI-007", "Locked card or room", "Tapped while locked", "3-degree rotation wiggle, 2 cycles, then rest; lock medallion pulses once", 220, "ease-in-out", False, "UI", "Next tap restarts once", "Static lock medallion with text notice", "SFX-UI-010", "N/A", "P2"),
    ("ANM-UI-008", "Confirm/success button", "Successful action", "Cream flash across button face plus check seal pop", 260, "ease-out", False, "UI + particle", "Fades immediately on new state", "No flash; check seal appears statically for 260 ms", "SFX-UI-009", "N/A", "P2"),
    ("ANM-UI-009", "Input/button", "Invalid action", "2 px horizontal shake, 3 cycles, with soft ink dot", 240, "ease-in-out", False, "UI", "Next input restarts", "No shake; ink dot remains 600 ms", "SFX-UI-011", "N/A", "P2"),
    ("ANM-UI-010", "Toggle", "Toggle on/off", "Knob slides 120 px and settles with 4% squash; glyph swaps", 140, "ease-out", False, "UI", "Reverse from current position", "Instant knob jump and glyph swap", "SFX-UI-003/004", "N/A", "P1"),
    ("ANM-UI-011", "Tab", "Tab selected", "Gold underline draws in 160 ms; content crossfades", 160, "ease-out", False, "UI", "New tab press redirects underline", "Underline appears instantly; content crossfades 80 ms", "SFX-UI-007", "N/A", "P2"),
    ("ANM-UI-012", "Book card", "Card selected", "Card lifts 8 px, shadow grows, cover window brightens", 160, "ease-out", False, "UI", "Deselect reverses", "Card gets 4 px gold outline and full shadow; no lift motion", "SFX-UI-001", "N/A", "P2"),
    ("ANM-UI-013", "Book card", "Idle on shelf", "Cover window glints softly every 2.4 s for restored books only", 2400, "sine", True, "UI", "Pauses when popup open", "No glint; static gold corner marker", "N/A", "N/A", "P3"),
    ("ANM-UI-014", "Star row", "Star earned", "Star scales 0 to 1.18 to 1.0 with gold fill sweeping from bottom", 360, "ease-out back 1.18", False, "UI + particle", "Jumps to filled star after 180 ms", "Filled star crossfades in 120 ms; fold shape still changes", "SFX-UI-008", "HAP-004 light", "P2"),
    ("ANM-UI-015", "Progress bar", "Progress value changes", "Ribbon fill extends to target with stitched end cap", 300, "ease-out", False, "UI", "Starts from current fill", "Fill jumps to target instantly", "N/A", "N/A", "P2"),
    ("ANM-UI-016", "Lamplight counter", "Lamplight increases", "Lantern icon hops once; number counts up with rolling digits", 600, "ease-out", False, "UI + particle", "Tap skips count-up to final number", "Final number appears with lantern outline pop; no count animation", "SFX-UI-009", "N/A", "P2"),
    ("ANM-UI-017", "Toast", "Toast shown", "Toast slides up 24 px from bottom and fades in", 180, "ease-out", False, "UI", "New toast replaces after current out", "Instant show with static frame", "SFX-UI-005", "N/A", "P2"),
    ("ANM-UI-018", "Toast", "Toast dismisses", "Toast fades and slides down 16 px", 160, "ease-in", False, "UI", "Immediate on scene change", "Instant hide", "N/A", "N/A", "P3"),
    ("ANM-UI-019", "Tooltip", "Tooltip shown", "Small parchment tooltip fades in above target", 140, "ease-out", False, "UI", "Hide on focus leave", "Instant show", "N/A", "N/A", "P3"),
    ("ANM-UI-020", "Locked node", "Unlock condition becomes true", "Padlock opens, hops, leaves a gold check seal and fades", 320, "ease-out back 1.05", False, "UI + particle", "Cannot interrupt; finishes before screen change", "Padlock swaps to check seal statically", "SFX-UI-009", "HAP-004 light", "P2"),
    ("ANM-UI-021", "Focus ring", "Focus enters", "Ring draws in 120 ms with 2 px cream inner line", 120, "ease-out", False, "UI", "Moves immediately to new focus", "Instant ring", "N/A", "N/A", "P1"),
    ("ANM-UI-022", "Hint button and marker", "Hint available/auto-assist pulse", "Soft gold outline pulse, 3 beats, then stops until next hint", 700, "sine", True, "UI", "Stops when hint opened", "Static gold outline for 2100 ms", "SFX-UI-012", "N/A", "P2"),
    ("ANM-UI-023", "Badge", "Badge count increases", "Badge pops 1.0 to 1.2 to 1.0", 220, "ease-out back 1.2", False, "UI", "Restart on new count", "Instant badge update", "N/A", "N/A", "P3"),
    ("ANM-UI-024", "Scroll list", "Reach top/bottom with overscroll", "List eases 12 px past edge and springs back", 180, "ease-out", False, "UI", "Drag input overrides", "No overscroll; hard clamp", "N/A", "N/A", "P3"),
    ("ANM-UI-025", "List item", "Item selected", "Row shifts 6 px left and left gold bar grows", 140, "ease-out", False, "UI", "New selection moves marker", "Gold bar and bold weight change only", "SFX-UI-007", "N/A", "P3"),
    ("ANM-UI-026", "Lamplight chip", "Lamplight spent", "Lantern icon dips 4 px and returns; number rolls down", 260, "ease-out", False, "UI", "Skips to final value", "Final number appears immediately with minus glyph", "SFX-UI-009", "N/A", "P2"),
    ("ANM-UI-027", "Reward claim", "Reward claimed", "Brass stamp presses onto card with 6 px squash and leaves a check seal", 300, "ease-out", False, "UI + particle", "Cannot interrupt; stamp completes", "Check seal appears statically", "SFX-UI-009", "HAP-004 light", "P2"),
    ("ANM-UI-028", "Panel", "Panel opens", "Panel unfolds from top edge with 4 px overshoot", 200, "ease-out back 1.03", False, "UI", "Close reverses from current", "Instant panel show", "SFX-UI-005", "N/A", "P2"),
    ("ANM-UI-029", "Panel", "Panel closes", "Panel folds upward and fades", 160, "ease-in", False, "UI", "Cannot interrupt", "Instant hide", "SFX-UI-006", "N/A", "P2"),
    ("ANM-UI-030", "UI page turn", "Page header or tab page changes", "Virtual paper page turns right-to-left within its frame", 320, "ease-in-out", False, "UI", "Snaps to end on second tap", "Content crossfades in 100 ms; no page rotation", "SFX-UI-012", "N/A", "P3"),
]
for row in UI_ANIMS:
    add_anim(*row)

HUB_ANIMS = [
    ("ANM-HUB-001", "Shop room", "Room restoration confirmed", "Faded sketch blooms with watercolour, props pop up from floor with 6 px overshoot, warm lamp glows on", 1400, "ease-out", False, "Environment + particle + UI", "Cannot interrupt; purchase already committed", "Crossfade sketch to restored overlay in 300 ms; no prop bounce", "SFX-UI-008", "HAP-006", "P1"),
    ("ANM-HUB-002", "Book cover", "Book fully restored", "Cover lifts from result screen and flies in an arc to its shelf socket, settling with a soft bounce", 700, "ease-in-out", False, "UI + particle", "Tap skips flight; cover lands immediately", "Cover crossfades into shelf socket; socket ring pulses once", "SFX-UI-009", "N/A", "P1"),
    ("ANM-HUB-003", "Blank Book", "Hub idle with 0-6 books / 7 books", "Faint gold flourish breathes; at 7/8 it glows brighter and ribbon lifts", 2200, "sine", True, "Environment + particle", "Pauses when popup open", "Static glow levels: dim at 0-6, bright at 7; no breathing", "N/A", "N/A", "P3"),
    ("ANM-HUB-004", "Shelf card", "Book card opened", "Card lifts 12 px toward camera, rotates to 1 degree and shadow deepens", 220, "ease-out", False, "UI", "Back returns card to shelf", "Card gets 4 px outline and opens immediately", "SFX-UI-005", "N/A", "P2"),
    ("ANM-HUB-005", "Story Atlas node", "New node unlocked", "Node pin drops from above, lands with 5 px squash and draws a gold path segment", 500, "ease-out back 1.08", False, "UI + particle", "Skips to final drawn path", "Node appears with static gold ring; path shown complete", "SFX-UI-009", "N/A", "P2"),
    ("ANM-HUB-006", "Rescued character", "Character first appears in hub", "Character enters from room side with 2-step hop, waves, settles into idle", 600, "ease-out", False, "Environment", "Tap skips to idle", "Character crossfades in at idle pose", "SFX-CHAR-004", "N/A", "P3"),
]
for row in HUB_ANIMS:
    add_anim(*row)

MAP_ANIMS = [
    ("ANM-MAP-001", "Story Atlas", "Atlas tab opened", "Atlas unrolls downward from the ribbon bar", 400, "ease-out", False, "UI", "Tap skips to open", "Atlas shown fully open with 100 ms fade", "SFX-UI-012", "N/A", "P2"),
    ("ANM-MAP-002", "Book node", "Node becomes available", "Pin rises 8 px and its ribbon unfurls", 450, "ease-out back 1.05", False, "UI", "Skips to final", "Static pin and ribbon", "SFX-UI-009", "N/A", "P2"),
    ("ANM-MAP-003", "Chapter path", "Previous book restored", "Dotted gold path draws from previous pin to next pin", 600, "ease-in-out", False, "UI + particle", "Skips to full path", "Path appears fully drawn", "SFX-UI-012", "N/A", "P3"),
    ("ANM-MAP-004", "Chapter ribbon", "Chapter completed", "Ribbon unfurls with 4 px overshoot and gets a small gold rosette", 500, "ease-out back 1.04", False, "UI + particle", "Skips to final", "Ribbon appears with rosette statically", "SFX-UI-008", "N/A", "P2"),
]
for row in MAP_ANIMS:
    add_anim(*row)

BIND_ANIMS = [
    ("ANM-BIND-001", "Quire Stack", "Idle on press screen", "Top leaf corner lifts and settles gently every 2 s", 2000, "sine", True, "Environment", "Stops on drag/merge", "Static edge highlight", "N/A", "N/A", "P3"),
    ("ANM-BIND-002", "Quire Stack", "Draw tapped while empty", "Stack nudges up 8 px and back with a dashed leaf outline", 180, "ease-out", False, "UI", "Next draw restarts", "Static dashed outline for 600 ms", "SFX-BIND-009", "N/A", "P2"),
    ("ANM-BIND-003", "Tray leaf / hint target", "Hint highlights or leaf idle", "Leaf lifts 3 px, gold outline pulses 2 times over 900 ms, small arrow bobs above", 900, "sine", True, "UI + environment", "Stops on pick or hint close", "Static gold outline and static arrow", "SFX-UI-012", "N/A", "P1"),
    ("ANM-BIND-004", "Tray leaf", "Pointer down on leaf", "Leaf scales to 1.06, shadow grows and tilts 2 degrees toward drag", 90, "ease-out", False, "UI", "Drop or cancel restores", "Leaf gets 4 px gold outline and lifts palette; no scale", "SFX-BIND-001", "HAP-001", "P1"),
    ("ANM-BIND-005", "Dragged leaf", "Leaf dragged", "Leaf follows pointer with 30 ms smoothing and trails a faint gold thread", 120, "ease-out", True, "UI + particle", "Snap or cancel ends", "Leaf follows pointer 1:1 with no trail or tilt", "SFX-BIND-002", "N/A", "P1"),
    ("ANM-BIND-006", "Dragged leaf", "Valid drop target entered", "Target slot brightens, valid handles pop and leaf snaps 6 px toward target centre", 120, "ease-out", False, "UI", "Leave target reverses brightness", "Static valid outline and handle shapes", "SFX-BIND-003", "N/A", "P1"),
    ("ANM-BIND-007", "Two tier-1 leaves", "Merge to tier 2", "Leaves slide together, fold once, flash cream-gold, and become a tier-2 leaf with a 6% overshoot pop", 260, "ease-out back 1.06", False, "Environment + particle", "Input queued; animation always completes to committed state", "Crossfade two leaves into tier-2 leaf in 100 ms with static spark", "SFX-BIND-005", "HAP-002", "P1"),
    ("ANM-BIND-008", "Two tier-2 leaves", "Merge to tier 3", "Leaves fold twice with a rising gold ribbon spiral and become a tier-3 leaf with a 10% pop", 360, "ease-out back 1.10", False, "Environment + particle", "Input queued; completes", "Crossfade into tier-3 leaf in 120 ms with static gold outline", "SFX-BIND-006", "HAP-002", "P1"),
    ("ANM-BIND-009", "Page leaf / Contents Card", "Page binds to matching slot", "Leaf straightens into a page card, slides into slot, slot frame ribbons close and check seal pops", 280, "ease-out", False, "UI + particle", "Completes before next action", "Page card crossfades into slot with static check seal", "SFX-BIND-007", "HAP-003", "P1"),
    ("ANM-BIND-010", "Tray leaf", "Shelve leaf", "Leaf arcs down into Quire Stack bottom and cards shuffle 6 px", 220, "ease-in-out", False, "UI", "Completes; tray slot frees at end", "Leaf crossfades to stack bottom; tray slot clears instantly", "SFX-BIND-004", "N/A", "P1"),
    ("ANM-BIND-011", "Quire Stack", "Draw leaf", "Top leaf lifts to camera, arcs to first free tray slot and snaps in with 4 px overshoot", 160, "ease-out", False, "UI", "Completes; tray occupancy updates at end", "Leaf appears in slot with 80 ms fade; no arc", "SFX-BIND-003", "N/A", "P1"),
    ("ANM-BIND-012", "Leaf and target", "Invalid merge or wrong slot", "Leaf returns to origin along a short arc; target gives a 2 px wave; ink dot appears for 300 ms", 240, "ease-in-out", False, "UI", "New input after return", "Leaf returns instantly with static ink dot and target outline", "SFX-BIND-008", "N/A", "P1"),
    ("ANM-BIND-013", "Press Jam bar", "Press Jam detected", "Recovery bar rises from bottom; tray border gently contracts once; Undo/Rewind takes focus", 320, "ease-out", False, "UI", "Focus moves to Rewind; other press input disabled", "Bar appears statically; focus ring on Rewind", "SFX-BIND-009", "N/A", "P1"),
    ("ANM-BIND-014", "Contents Card", "Fourth slot filled", "Four slot ribbons weave into a gold cord across the card; card rises 8 px; pressed stamp lands", 420, "ease-out back 1.04", False, "UI + particle", "Cannot interrupt", "Gold cord and stamp appear statically; 120 ms fade", "SFX-BIND-012", "HAP-003", "P1"),
    ("ANM-BIND-015", "Completed book", "Book opens", "Book cover opens in 3D-looking paper layers, pages fan into a doorway of light and the world preview shows", 800, "ease-in-out", False, "UI + environment + particle", "Tap skips to Enter Book button visible", "Book opens via 120 ms crossfade to doorway card; no fan motion", "SFX-BIND-010", "HAP-004 light", "P1"),
    ("ANM-BIND-016", "Press payoff", "Press completes with 3 stars", "Scribble loops, gold confetti of page corners falls for 900 ms, press lamp glows", 900, "ease-out", False, "UI + particle", "Tap skips confetti", "Static gold star card and single outline pulse", "SFX-BIND-012", "HAP-004 light", "P2"),
]
for row in BIND_ANIMS:
    add_anim(*row)

WORLD_ANIMS = [
    ("ANM-WORLD-001", "Silence tear marker", "Noah idle in world", "Tear outline breathes 3% with two drifting ink wisps", 1600, "sine", True, "Environment + particle", "Stops when weave opens", "Static marker with diamond prompt visible when in range", "N/A", "N/A", "P2"),
    ("ANM-WORLD-002", "Silence tear", "Interact confirmed", "Tear unfolds into paper shards, opening the Story Weave overlay and zooming camera 8%", 420, "ease-out", False, "Environment + particle + camera", "Completes before weave accepts input", "Tear crossfades to open frame in 120 ms; no camera zoom", "SFX-WORLD-002", "N/A", "P1"),
    ("ANM-WORLD-003", "World stage", "Weave overlay opens", "World dims 35% and zooms 8% toward gate; weave frame slides in", 320, "ease-out", False, "Camera + UI", "Completes before placing", "World holds static dim; weave frame appears without zoom", "SFX-UI-005", "N/A", "P1"),
    ("ANM-WORLD-004", "World stage", "Weave overlay closes", "Zoom returns to full stage and dim lifts", 240, "ease-in-out", False, "Camera + UI", "Completes before walking", "Instant restore of stage brightness and scale", "SFX-UI-006", "N/A", "P1"),
    ("ANM-WORLD-005", "Weave frame", "Page placed", "Page card arcs from satchel into frame and settles with 3% overshoot", 180, "ease-out", False, "UI", "Remove reverses", "Page appears in frame with 80 ms fade", "SFX-WORLD-003", "N/A", "P1"),
    ("ANM-WORLD-006", "Weave frames", "Bind Story correct", "Frames clap together, ribbons connect in order, check seal pops and pages dissolve into light threads toward the scene", 420, "ease-out", False, "UI + particle + environment", "Completes into gate restore", "Static gold cord between frames and check seal; no dissolve motion", "SFX-WORLD-004", "HAP-004", "P1"),
    ("ANM-WORLD-007", "Weave frames", "Bind Story not yet", "Frames wobble 2 degrees and return; ink dot marks the first wrong frame; pages return to satchel", 300, "ease-in-out", False, "UI", "New placement allowed after return", "Static ink dot and clue text; no wobble", "SFX-WORLD-003", "N/A", "P2"),
    ("ANM-WORLD-008", "World stage segment", "Gate solved", "Warm heal wash expands from the tear across the stage third; colour returns; props rise from flat paper into 2.5D depth", 1200, "ease-out", False, "Environment + particle + camera", "Tap skips to fully healed segment", "Segment crossfades from silence palette to full colour in 250 ms; no prop rise", "SFX-WORLD-006", "HAP-005", "P1"),
    ("ANM-WORLD-009", "Heart Page", "Third gate solved and Heart Page reached", "Heart Page rises from pedestal, pages flip, gold thread connects world to book, camera eases back", 1500, "ease-in-out", False, "Environment + particle + camera", "Tap skips to full restore", "Heart Page appears statically with gold cord; no rise or camera pull", "SFX-WORLD-010", "HAP-005", "P1"),
    ("ANM-WORLD-010", "Whole world", "Final gate + Heart Page complete", "World-wide light bloom, NPC thank-you pose, restored overlay settles, confetti of tiny paper motif shapes drifts for 2.4 s", 3200, "ease-out", False, "Environment + particle + camera", "Tap skips to Book Restored", "Restored overlay crossfades in over 300 ms; NPC static pose; no bloom or confetti motion", "SFX-WORLD-006", "HAP-005", "P1"),
    ("ANM-WORLD-011", "Noah", "Walking", "Procedural bob and shadow squash synced with walk sheet; 4-frame footstep cadence at 120 px/s", 600, "linear", True, "Environment", "Stops cleanly on idle", "Walk sheet still plays at 6 fps; no bob or shadow motion", "SFX-WORLD-001", "N/A", "P2"),
    ("ANM-WORLD-012", "Noah", "Interact", "Noah leans in and reaches toward tear; companion sparkle at hand", 320, "ease-out", False, "Environment + particle", "Completes before weave opens", "Static interact pose and sparkle", "SFX-CHAR-002", "N/A", "P2"),
    ("ANM-WORLD-013", "Dialogue overlay", "Story beat shown", "Portrait frame slides in from left, speech paper unfurls from nameplate, advance chevron bobs", 180, "ease-out", False, "UI", "Tap advances only after 150 ms", "Dialogue appears statically with chevron", "SFX-UI-012", "N/A", "P1"),
    ("ANM-WORLD-014", "Keepsake Note / hint target", "Keepsake idle and hint", "Note bobs 4 px with three-star glint every 1 s; hint adds static outline plus arrow", 1000, "sine", True, "Environment + particle", "Stops on collect or hint clear", "Static note with gold outline; glint sprite static", "N/A", "N/A", "P3"),
    ("ANM-WORLD-015", "World ambient particles", "Stage active", "Slow paper breeze carries 8-14 tiny leaves or motes across foreground over 5 s", 5000, "linear", True, "Particle", "Pauses on pause/weave/popup", "All ambient particles hidden", "N/A", "N/A", "P3"),
]
for row in WORLD_ANIMS:
    add_anim(*row)

# Generated character sheets (25)
CHAR_SHEETS = [
    ("ANM-CHAR-001", "Noah — idle and walk", "AST-CHAR-001", "Noah full-body, 5 columns x 2 rows of 256x320 px cells; row 1: 4-frame idle loop (cell 5 empty); row 2: 6-frame walk loop; side-3/4 view facing right; idle 6 fps, walk 10 fps", "Noah idle/ready and walk cycles", "Same Noah identity as AST-CHAR-001, full body with mustard scarf, teal satchel, cream shirt, brown trousers and boots; 2.5D paper-cut depth with top-left light, 4 px ink outline and soft separate shadow in every cell; transparent background; no text"),
    ("ANM-CHAR-002", "Noah — interact", "AST-CHAR-001", "Noah full-body, 6 columns x 1 row of 256x320 px cells; 6-frame non-loop interaction (kneel/reach/place/touch/return); 10 fps", "Noah reaches toward a tear or page", "Same Noah identity and outfit; sequence: lean forward, reach hand, touch, bright eyes, return, idle; transparent cells; no text"),
    ("ANM-CHAR-003", "Noah — celebrate", "AST-CHAR-001", "Noah full-body, 6 columns x 1 row of 256x320 px cells; 6-frame non-loop celebration (crouch, jump, arms up, land, proud hold, settle); 12 fps", "Noah celebrates a restored world", "Same Noah identity; joyful but not exaggerated; satchel swings with follow-through; transparent cells; no text"),
    ("ANM-CHAR-004", "Noah — gentle and surprised", "AST-CHAR-001", "Noah full-body, 6 columns x 1 row of 256x320 px cells; frames 1-3 gentle listening pose, frames 4-6 surprised soft gasp; 8 fps", "Noah quiet story reaction", "Same Noah identity; gentle pose rests hand on satchel, surprised pose has hands open and raised brows, never fearful; transparent cells; no text"),
    ("ANM-CHAR-005", "Scribble — idle", "AST-CHAR-002", "6 columns x 1 row of 192x192 px cells; 6-frame idle loop: bob, blink, tail curl, blink, tilt, loop; 8 fps", "Scribble hovers in hub and world", "Same Scribble identity: indigo ink blot, gold eyes, comma tail, paper highlight, cream collar; transparent cells; no text"),
    ("ANM-CHAR-006", "Scribble — point", "AST-CHAR-002", "6 columns x 1 row of 192x192 px cells; 6-frame non-loop hint gesture: turn, stretch, point, wiggle, nod, return; 10 fps", "Scribble gives a hint gesture", "Same Scribble identity; pointing pose stretches one ink arm toward screen-right; transparent cells; no text"),
    ("ANM-CHAR-007", "Scribble — cheer", "AST-CHAR-002", "6 columns x 1 row of 192x192 px cells; 6-frame non-loop cheer: squash, jump loop, star eyes, spin, happy settle, loop; 12 fps", "Scribble celebrates a merge or restore", "Same Scribble identity; joyful motion with looping comma tail; transparent cells; no text"),
    ("ANM-CHAR-008", "Wren — idle and read", "AST-CHAR-004", "6 columns x 1 row of 256x320 px cells; 6-frame idle loop: breathing, thumb compass, folded arms, soft look around; 6 fps", "Wren idle in hub and Arrival in WLD-01", "Same Captain Wren identity, full body navy coat, red scarf, brass compass; transparent cells; no text"),
    ("ANM-CHAR-009", "Wren — thank-you", "AST-CHAR-004", "6 columns x 1 row of 256x320 px cells; 6-frame non-loop thank-you: hand on heart, nod, small smile, compass tap, relax; 8 fps", "Wren thanks Noah after Book 1", "Same Wren identity; warm but restrained; transparent cells; no text"),
    ("ANM-CHAR-010", "Quill — idle and turn", "AST-CHAR-005", "6 columns x 1 row of 256x320 px cells; 6-frame idle loop: still posture, cap pen, uncap pen, glance, careful step, return; 6 fps", "Quill appears at hub threshold and WLD-08 fork", "Same Mr. Quill identity, tall grey coat, red pen, raven-feather collar; gentle, never menacing; transparent cells; no text"),
    ("ANM-CHAR-011", "Quill — soften and retreat", "AST-CHAR-005", "6 columns x 1 row of 256x320 px cells; 6-frame non-loop: listens, lowers pen, closes eyes, small bow, steps back, seated reading pose; 8 fps", "Quill accepts the next page in finale and epilogue", "Same Quill identity; red pen lowers and tucks away; transparent cells; no text"),
    ("ANM-CHAR-012", "Tock — idle", "AST-CHAR-006", "4 columns x 1 row of 192x192 px cells; 4-frame idle loop: wing twitch, head tilt, key turn, blink; 6 fps", "Tock idle in WLD-02", "Same Tock identity: brass clockwork sparrow, blue glass wing, wind-up key, paper chest; transparent cells; no text"),
    ("ANM-CHAR-013", "Tock — thank-you", "AST-CHAR-006", "6 columns x 1 row of 192x192 px cells; 6-frame non-loop thank-you: hop, wing open, sing pose, twirl, perch, settle; 10 fps", "Tock thanks Noah", "Same Tock identity; happy chirp pose, wing glints blue; transparent cells; no text"),
    ("ANM-CHAR-014", "Lumi — idle", "AST-CHAR-007", "4 columns x 1 row of 256x320 px cells; 4-frame idle loop: sleepy sway, lantern swing, hair bounce, blink; 6 fps", "Lumi idle in WLD-03", "Same Lumi identity: yellow hooded cape, star freckles, unlit brass lantern; transparent cells; no text"),
    ("ANM-CHAR-015", "Lumi — thank-you", "AST-CHAR-007", "6 columns x 1 row of 256x320 px cells; 6-frame non-loop thank-you: lifts lantern, surprised smile, little yawn, wave, settle; 8 fps", "Lumi thanks Noah", "Same Lumi identity; lantern glows warm by frame 3; transparent cells; no text"),
    ("ANM-CHAR-016", "Orin — idle", "AST-CHAR-008", "4 columns x 1 row of 256x320 px cells; 4-frame idle loop: leaf crown flutter, flute twirl, breath, look up; 6 fps", "Orin idle in WLD-04", "Same Orin identity: leaf crown, moss apron, branch flute; transparent cells; no text"),
    ("ANM-CHAR-017", "Orin — thank-you", "AST-CHAR-008", "6 columns x 1 row of 256x320 px cells; 6-frame non-loop thank-you: flute to lips, eyes close, smile, small bow, relax; 8 fps", "Orin thanks Noah", "Same Orin identity; gentle, bittersweet warmth; transparent cells; no text"),
    ("ANM-CHAR-018", "Vale — idle", "AST-CHAR-009", "4 columns x 1 row of 256x320 px cells; 4-frame idle loop: visor tap, satchel check, weight shift, look ahead; 6 fps", "Vale idle in WLD-05", "Same Vale identity: silver hair, amber visor, teal courier uniform, glass-letter satchel; transparent cells; no text"),
    ("ANM-CHAR-019", "Vale — thank-you", "AST-CHAR-009", "6 columns x 1 row of 256x320 px cells; 6-frame non-loop thank-you: stops running, breath out, hand on heart, smile, nod; 8 fps", "Vale thanks Noah", "Same Vale identity; amber visor lifts slightly; transparent cells; no text"),
    ("ANM-CHAR-020", "Nima — idle", "AST-CHAR-010", "4 columns x 1 row of 256x320 px cells; 4-frame idle loop: name tag sway, spectacles adjust, shawl settle, smile; 6 fps", "Nima idle in WLD-06", "Same Nima identity: plum headscarf, brass name tags, rose-and-teal shawl, spectacles; transparent cells; no text"),
    ("ANM-CHAR-021", "Nima — thank-you", "AST-CHAR-010", "6 columns x 1 row of 256x320 px cells; 6-frame non-loop thank-you: touches name tag, surprised, proud smile, hand on heart, nod; 8 fps", "Nima thanks Noah", "Same Nima identity; warm proud expression; transparent cells; no text"),
    ("ANM-CHAR-022", "The Stray — idle", "AST-CHAR-011", "4 columns x 1 row of 256x320 px cells; 4-frame idle loop: patch flutter, paper crown tilt, shy shuffle, button-eye blink; 6 fps", "The Stray idle in WLD-07", "Same Stray identity: patchwork scraps, mismatched sleeves, button eyes, paper crown, sewn paper heart; transparent cells; no text"),
    ("ANM-CHAR-023", "The Stray — thank-you", "AST-CHAR-011", "6 columns x 1 row of 256x320 px cells; 6-frame non-loop thank-you: straightens crown, touches heart, stands tall, happy wave, settle; 8 fps", "The Stray thanks Noah", "Same Stray identity; confident gentle posture; transparent cells; no text"),
    ("ANM-CHAR-024", "The First Line — idle", "AST-CHAR-012", "4 columns x 1 row of 256x320 px cells; 4-frame idle loop: ink ribbon sway, two dot-eye blink, hand drift, paper glow breathe; 6 fps", "The First Line idle in WLD-08", "Same First Line identity: single flowing gold ink line, cream paper face, two dot eyes, dawn glow; transparent cells; no text"),
    ("ANM-CHAR-025", "The First Line — thank-you", "AST-CHAR-012", "6 columns x 1 row of 256x320 px cells; 6-frame non-loop thank-you: extends hand, brightens, bows head, opens palm with tiny star, settles; 8 fps", "The First Line thanks Noah at the final page", "Same First Line identity; gold line bright and continuous; transparent cells; no text"),
]
for aid, name, base_ast, spec, trig, desc in CHAR_SHEETS:
    add_anim(aid, name, trig, desc + f" Sheet spec: {spec}", 0, "frame-step", "loop" in trig.lower(), "Sprite sheet", "Completes current frame; state change snaps to idle frame", "Same frames played at half speed cap 6 fps; no extra motion; all frames static readable", "SFX-CHAR-* per narrative table", "N/A", "P1", True, spec)

CHAR_BY_PORTRAIT = {c[2]: c for c in CHARACTERS}
# Assign SFX by character sheet
CHAR_SHEET_SFX = {
    "ANM-CHAR-001": "SFX-WORLD-001", "ANM-CHAR-002": "SFX-WORLD-002", "ANM-CHAR-003": "SFX-CHAR-003", "ANM-CHAR-004": "SFX-CHAR-002",
    "ANM-CHAR-005": "SFX-CHAR-004", "ANM-CHAR-006": "SFX-CHAR-004", "ANM-CHAR-007": "SFX-CHAR-006",
    "ANM-CHAR-008": "SFX-CHAR-007", "ANM-CHAR-009": "SFX-CHAR-007", "ANM-CHAR-010": "SFX-CHAR-008", "ANM-CHAR-011": "SFX-CHAR-008",
    "ANM-CHAR-012": "SFX-CHAR-009", "ANM-CHAR-013": "SFX-CHAR-009", "ANM-CHAR-014": "SFX-CHAR-010", "ANM-CHAR-015": "SFX-CHAR-010",
    "ANM-CHAR-016": "SFX-CHAR-011", "ANM-CHAR-017": "SFX-CHAR-011", "ANM-CHAR-018": "SFX-CHAR-012", "ANM-CHAR-019": "SFX-CHAR-012",
    "ANM-CHAR-020": "SFX-CHAR-013", "ANM-CHAR-021": "SFX-CHAR-013", "ANM-CHAR-022": "SFX-CHAR-014", "ANM-CHAR-023": "SFX-CHAR-014",
    "ANM-CHAR-024": "SFX-CHAR-015", "ANM-CHAR-025": "SFX-CHAR-015",
}
for anim in ANIMS:
    if anim["id"] in CHAR_SHEET_SFX:
        anim["sound"] = CHAR_SHEET_SFX[anim["id"]]

VFX_ANIMS = [
    ("ANM-VFX-001", "Reward VFX", "Press Streak step 1: first productive merge", "One 220 ms paper-mote burst in #F7D774 and cream, 8-12 particles, scale 1.0 to 1.08", 220, "ease-out", False, "Particle", "Stops emitting; existing particles finish", "Static #F7D774 diamond marker 220 ms, no particles", "SFX-BIND-005", "HAP-002", "P2"),
    ("ANM-VFX-002", "Reward VFX", "Press Streak step 2: second productive merge within 4 s", "Amber #F5B84B chevrons pop, 12-16 particles, scale to 1.12, paper ribbon glint", 280, "ease-out", False, "Particle", "Stops emitting; particles finish", "Static #F5B84B double-chevron card 280 ms", "SFX-BIND-005", "HAP-002", "P2"),
    ("ANM-VFX-003", "Reward VFX", "Press Streak step 3: third productive merge within 4 s", "Orange #F08F45 petal ring expands 1.0 to 1.25, 16-20 particles, brighter glow; streak cap", 340, "ease-out", False, "Particle + UI", "Stops emitting; particles finish", "Static #F08F45 petal card 340 ms", "SFX-BIND-005", "HAP-002", "P2"),
    ("ANM-VFX-004", "Reward VFX", "Binding a page after a streak or page bind", "Coral #E7684B sunburst behind the slot, 1.0 to 1.18 scale, gold ribbon", 420, "ease-out", False, "Particle + UI", "Stops; slot stays filled", "Static #E7684B sunburst card 420 ms", "SFX-BIND-007", "HAP-003", "P2"),
    ("ANM-VFX-005", "Reward VFX", "World segment restored / strong weave solve", "Rose #D9496B and violet snowflake burst, 24-30 particles, 1.0 to 1.3 scale, 150 ms quiet dip before", 600, "ease-out", False, "Particle + environment", "Stops emitting; overlay restore completes", "Static rose-and-violet starburst card 600 ms; no particle motion", "SFX-WORLD-006", "HAP-005", "P1"),
    ("ANM-VFX-006", "Reward VFX", "Milestone: world fully restored or room restored", "Violet #B35CFF and gold starburst with cream inner star, 36-44 particles, 1.0 to 1.35 scale, 1.2 s settle; reserved for milestones", 900, "ease-out", False, "Particle + UI + environment", "Stops emitting; milestone screen completes", "Static violet-gold starburst card 900 ms plus text label; no motion", "SFX-WORLD-006", "HAP-005", "P1"),
    ("ANM-VFX-007", "Confetti / result", "Book Restored or Perfect Binding", "30-50 paper stars and ribbon curls fall across the result card for 1.2 s; star burst at centre", 1200, "ease-out", False, "Particle + UI", "Tap skips; result remains", "Static star-burst card and confetti frame, no falling motion", "SFX-UI-008", "N/A", "P2"),
    ("ANM-VFX-008", "Camera", "Strong merge tier 3 or world restore", "Camera impulse 4 px horizontal, 3 px vertical, 3 cycles max, decay 180 ms", 180, "ease-out", False, "Camera", "Immediately cancels to rest", "No camera movement; outline pulse only", "N/A", "N/A", "P2"),
    ("ANM-VFX-009", "Time / camera feel", "World final restore payoff", "Brief 0.5x time scale for 500 ms on particle/ambient only, then eased back to 1.0 over 100 ms; gameplay input never slowed", 600, "ease-out", False, "Camera + particle", "Skipped to 1.0; no slow motion", "No time change; static brightened overlay and text", "N/A", "N/A", "P2"),
]
for row in VFX_ANIMS:
    add_anim(*row)

CAM_ANIMS = [
    ("ANM-CAM-001", "World camera", "Noah walks", "Camera follows Noah horizontally with 200 ms ease and clamps to world bounds; 0.5 px vertical drift", 200, "ease-out", False, "Camera", "Stops at bounds; never lags input state", "Camera snaps at 0.25 s intervals or fixed framing; no drift", "N/A", "N/A", "P2"),
    ("ANM-CAM-002", "World camera", "Weave opens/closes", "Camera zooms 8% toward gate and returns; paired with ANM-WORLD-003/004", 320, "ease-out", False, "Camera", "Completes; no input during", "No zoom; only overlay dim and frame", "N/A", "N/A", "P2"),
    ("ANM-CAM-003", "World camera", "Heart Page sequence", "Camera pulls back 6% to show restored world panorama over 500 ms", 500, "ease-in-out", False, "Camera", "Tap skips to final framing", "No pull-back; static wide frame", "N/A", "N/A", "P2"),
    ("ANM-CAM-004", "World camera", "Reduced motion enabled", "All camera follow, zoom and impulse disabled; static framing with clamped world view", 1, "none", False, "Camera", "Applies immediately on toggle", "This is the reduced-motion path", "N/A", "N/A", "P1"),
]
for row in CAM_ANIMS:
    add_anim(*row)

# Ambient layers: hub 4 + worlds 32
AMBIENT_ANIMS = []
amb_targets = [
    ("AST-HUB-001", "Hub far layer", "Rain streaks drift downward at 8 px/s, distant window lamp flickers 3%, no full-screen pulse", 12000),
    ("AST-HUB-002", "Hub mid layer", "Dust motes drift slowly, hanging paper stars sway 1.5 degrees", 14000),
    ("AST-HUB-003", "Hub near layer", "Cursor-like paper breeze moves a single loose page corner and lamp glow breathes 2%", 10000),
    ("AST-HUB-004", "Hub foreground layer", "Pendant lamp sways 1 degree, trailing ivy sways 2 degrees, 8 dust motes", 8000),
]
for ast_id, target, desc, dur in amb_targets:
    AMBIENT_ANIMS.append((target, f"{target} active", desc, dur))
for w in WORLDS:
    ids = WORLD_ASSET_IDS[w["id"]]
    AMBIENT_ANIMS.append((f"{w['id']} far layer", f"{w['name']} far layer active", f"{w['short']} far motif moves subtly: clouds or haze drift at 4 px/s, glow breathes 2%, no full-screen flash", 14000))
    AMBIENT_ANIMS.append((f"{w['id']} mid layer", f"{w['name']} mid layer active", f"{w['short']} mid motif sways or bobs 1-2 degrees, small window or lantern glints every 5-7 s", 12000))
    AMBIENT_ANIMS.append((f"{w['id']} near layer", f"{w['name']} near layer active", f"{w['short']} near prop has one slow 1-degree idle sway; tear markers breathe 3%", 10000))
    AMBIENT_ANIMS.append((f"{w['id']} foreground layer", f"{w['name']} foreground layer active", f"{w['short']} foreground motif sways 2 degrees or drifts 6 px/s, opacity at or below 70%, 6-10 motes", 8000))
for i, (target, trig, desc, dur) in enumerate(AMBIENT_ANIMS, start=1):
    add_anim(f"ANM-AMB-{i:03d}", target, trig, desc, dur, "sine", True, "Environment + particle", "Pauses on pause, popup, weave or screen hidden; resumes at phase 0", "Layer held static; all ambient particles hidden and parallax set to 0", "N/A", "N/A", "P3")

TUT_ANIMS = [
    ("ANM-TUT-001", "Tutorial hand", "Tap prompt shown", "Paper-glove hand bobs 12 px above target and taps twice per 700 ms; tap ring expands once", 700, "ease-in-out", True, "UI", "Stops on correct input or Skip", "Static hand at target with gold ring; no bob", "SFX-UI-012", "N/A", "P1"),
    ("ANM-TUT-002", "Tutorial hand", "Drag prompt shown", "Hand traces a dashed path from source to target and returns, 900 ms loop", 900, "ease-in-out", True, "UI", "Stops once drag starts", "Dashed path shown complete with hand at target; no motion", "SFX-UI-012", "N/A", "P1"),
    ("ANM-TUT-003", "Tutorial highlight", "Target must be noticed", "Target outline breathes 3% with a soft gold outer glow, 800 ms loop", 800, "sine", True, "UI", "Stops on correct input or Skip", "Static 4 px gold outline; no pulse", "N/A", "N/A", "P1"),
]
for row in TUT_ANIMS:
    add_anim(*row)

END_ANIMS = [
    ("ANM-END-001", "Book Restored screen", "Result screen opens", "Parchment result card rises 48 px and settles; world hero image frames behind", 360, "ease-out back 1.03", False, "UI + camera", "Tap skips to final", "Result card appears statically", "SFX-UI-005", "N/A", "P1"),
    ("ANM-END-002", "Star row", "Each star revealed", "Stars reveal one at a time 220 ms apart; filled star scales to 1.18 and settles; empty star stays outline", 420, "ease-out back 1.18", False, "UI + particle", "Tap skips remaining stars to final", "All stars appear statically; filled/unfilled differ by shape", "SFX-UI-008", "HAP-004 light", "P1"),
    ("ANM-END-003", "Lamplight reward", "First-clear count-up", "Lamplight numbers count from old to new over 600 ms with lantern hop; '+3' floats up", 600, "ease-out", False, "UI + particle", "Tap skips to final", "Final number and '+3' label appear statically", "SFX-UI-009", "N/A", "P2"),
    ("ANM-END-004", "Next book preview", "Next book unlocked", "Next book card slides in 24 px and its cover glows once", 300, "ease-out", False, "UI", "Tap skips", "Card appears statically with glow outline", "N/A", "N/A", "P2"),
    ("ANM-END-005", "Finale title", "Book 8 epilogue", "Bookplate title unfurls with gold ribbon; library doors open behind; ending line fades in", 1200, "ease-out", False, "UI + environment", "Tap skips to full title", "Title and line appear statically over library background", "SFX-WORLD-010", "N/A", "P1"),
]
for row in END_ANIMS:
    add_anim(*row)

ANIM_BY_ID = {x["id"]: x for x in ANIMS}

# ---------------------------------------------------------------------------
# Audio specification
# ---------------------------------------------------------------------------
SFX: list[dict] = []


def add_sfx(sid, target, action, desc, variants, length_ms, pitch, priority, mix, substitute):
    SFX.append({"id": sid, "target": target, "action": action, "desc": desc, "variants": variants,
                "length_ms": length_ms, "pitch": pitch, "priority": priority, "mix": mix, "substitute": substitute})


UI_SFX = [
    ("SFX-UI-001", "Button", "Tap/confirm", "Soft paper-wrapped wooden tap with tiny brass ring", 3, 90, "+/-2%", "P1", "UI", "Button press state AND focus/selection outline visible for 120 ms"),
    ("SFX-UI-002", "Back", "Back/return", "Soft downward paper slide", 2, 110, "+/-2%", "P1", "UI", "Parent screen transition visible"),
    ("SFX-UI-003", "Toggle", "Toggle on", "Small warm click rising a step", 2, 100, "+/-2%", "P2", "UI", "Knob moves right, gold fill and check glyph appear"),
    ("SFX-UI-004", "Toggle", "Toggle off", "Small warm click falling a step", 2, 100, "+/-2%", "P2", "UI", "Knob moves left, parchment track and dash glyph appear"),
    ("SFX-UI-005", "Popup", "Popup open", "Soft page lift whoosh", 2, 160, "+/-3%", "P2", "UI", "Popup frame visible immediately"),
    ("SFX-UI-006", "Popup", "Popup close", "Short paper settle", 2, 140, "+/-3%", "P2", "UI", "Parent screen visible immediately"),
    ("SFX-UI-007", "Tab", "Tab switch", "Tiny page flip with muted chime", 2, 100, "+/-2%", "P2", "UI", "Gold underline and content change"),
    ("SFX-UI-008", "Star / reward", "Star earned, milestone accent", "Bright celesta-like paper chime on a rising pentatonic note", 3, 320, "+/-1%", "P1", "SFX", "Star fills and pops; filled/unfilled differ by shape"),
    ("SFX-UI-009", "Reward claim", "Reward or unlock claimed", "Warm short marimba-and-ribbon chime", 2, 360, "+/-2%", "P1", "SFX", "Check seal and reward text appear"),
    ("SFX-UI-010", "Locked", "Locked card or room tapped", "Muted wooden knock with soft lock rattle", 2, 150, "+/-2%", "P3", "UI", "Lock medallion wiggle and locked text notice"),
    ("SFX-UI-011", "Error", "Invalid UI action or reset confirm", "Soft low paper thump, never buzzing or harsh", 2, 220, "-3%", "P2", "UI", "Ink dot or text message visible"),
    ("SFX-UI-012", "Page turn / hint", "Page turn, dialogue clue or hint appear", "Gentle paper swish with a tiny bell sparkle", 3, 260, "+/-3%", "P2", "SFX", "Clue text or highlight outline appears"),
]
for row in UI_SFX:
    add_sfx(*row)

BIND_SFX = [
    ("SFX-BIND-001", "Tray leaf", "Leaf picked up", "Soft parchment pluck with a small ink pop", 3, 100, "+/-3%", "P1", "SFX", "Leaf lifts with gold outline; `ANM-BIND-004`"),
    ("SFX-BIND-002", "Dragged leaf", "Leaf drag loop", "Whispery paper slide loop, very quiet", 3, 140, "+/-4%", "P3", "SFX", "Leaf follows pointer with gold outline"),
    ("SFX-BIND-003", "Leaf", "Leaf draw or snap into slot", "Crisp paper snap with soft felt landing", 3, 130, "+/-3%", "P1", "SFX", "Leaf snap animation; slot highlight"),
    ("SFX-BIND-004", "Leaf", "Leaf shelved", "Quick riffle as leaf slides to stack bottom", 3, 180, "+/-3%", "P2", "SFX", "Stack gains bottom leaf; slot frees"),
    ("SFX-BIND-005", "Merge tier 1 to 2", "Productive merge", "Two paper folds and a rising two-note marimba pop; first Press Streak note", 3, 260, "+/-2%", "P1", "SFX", "Tier-2 leaf visible with 2 notches; `ANM-BIND-007`"),
    ("SFX-BIND-006", "Merge tier 2 to 3", "Productive merge", "Richer three-note rising fold with ribbon shimmer; second/third Press Streak notes", 3, 360, "+/-2%", "P1", "SFX", "Tier-3 leaf visible with 3 notches; `ANM-BIND-008`"),
    ("SFX-BIND-007", "Page bind", "Page bound to Contents Card", "Paper slide plus warm brass latch and small chime", 3, 300, "+/-2%", "P1", "SFX", "Slot filled, check seal; `ANM-BIND-009`"),
    ("SFX-BIND-008", "Invalid merge", "Mismatched merge or wrong slot", "Soft muted paper bump with descending minor second, never buzzer", 3, 220, "-4%", "P2", "SFX", "Ink dot and target wave; `ANM-BIND-012`"),
    ("SFX-BIND-009", "Press Jam / empty stack", "Jam detected or empty draw", "Gentle wooden press creak and two soft taps, calming not alarming", 2, 340, "-3%", "P2", "SFX", "Jam bar visible with Rewind focused, or dashed leaf outline"),
    ("SFX-BIND-010", "Book open", "Book opens into world", "Deep paper cover opening with rising warm strings and page fan", 2, 900, "+/-1%", "P1", "SFX", "Book-open doorway visible; `ANM-BIND-015`"),
    ("SFX-BIND-011", "Undo", "Undo action", "Short reverse paper swish with tiny pluck", 3, 150, "+/-3%", "P2", "SFX", "Previous state visibly restored"),
    ("SFX-BIND-012", "Contents complete", "Fourth page bound", "Four-note rising pentatonic chime with ribbon flutter and quiet dip before", 2, 520, "+/-1%", "P1", "SFX", "Gold cord and stamp on card; `ANM-BIND-014`"),
]
for row in BIND_SFX:
    add_sfx(*row)

WORLD_SFX = [
    ("SFX-WORLD-001", "Noah footsteps", "Walking", "Soft boot on paper-and-earth surfaces, texture varies by world", 4, 110, "+/-4%", "P3", "SFX", "Walk sheet and shadow bob play; no audio needed for movement"),
    ("SFX-WORLD-002", "Silence tear", "Tear opens", "Paper unfurling with a soft rising airy shimmer", 2, 480, "+/-2%", "P1", "SFX", "Tear shards and weave frame visible; `ANM-WORLD-002`"),
    ("SFX-WORLD-003", "Page placed", "Page placed in weave frame", "Small paper place tap with muted bell", 3, 180, "+/-3%", "P1", "SFX", "Page card visible in frame; `ANM-WORLD-005`"),
    ("SFX-WORLD-004", "Weave page correct", "Bind Story submit correct", "Warm four-note paper-and-celesta cadence rising to a small chord", 3, 420, "+/-1%", "P1", "SFX", "Frames connect with gold cord and check seal; `ANM-WORLD-006`"),
    ("SFX-WORLD-005", "Weave complete", "Gate restored", "Airy release with soft world-specific colour instrument", 2, 700, "+/-1%", "P1", "SFX", "Heal wash and recoloured segment visible"),
    ("SFX-WORLD-006", "World restored", "Gate or world restoration payoff", "Full warm storybook chord with rising strings, world-specific instrument and soft paper confetti", 2, 1800, "+/-1%", "P0", "SFX", "Restored overlay and colour change visible; `ANM-WORLD-008` or `010`"),
    ("SFX-WORLD-007", "Keepsake Note", "Keepsake collected", "Two tiny glass notes and a paper sparkle", 2, 520, "+/-2%", "P2", "SFX", "Keepsake glint and collection toast; +1 Lamplight count-up"),
    ("SFX-WORLD-008", "Enter book door", "Enter Book confirmed", "Warm airy whoosh with page flutter", 2, 650, "+/-2%", "P1", "SFX", "Page curtain transition visible"),
    ("SFX-WORLD-009", "NPC greeting", "NPC beat shown or world entry", "Soft character-specific motif blended into the world theme", 3, 300, "+/-2%", "P2", "SFX", "Portrait, nameplate and dialogue text visible"),
    ("SFX-WORLD-010", "Heart Page / finale", "Heart Page or final line confirmed", "Lush gold-tinged swell with first line melody, paper harp and warm choir pad, no voices", 2, 1400, "+/-1%", "P0", "SFX", "Heart Page rise or bookplate reveal visible; `ANM-WORLD-009` or `ANM-END-005`"),
]
for row in WORLD_SFX:
    add_sfx(*row)

CHAR_SFX = [
    ("SFX-CHAR-001", "Noah", "Thoughtful hum", "Short boyish hummed two-note question", 3, 500, "+/-3%", "P3", "Voice", "Dialogue or thought pose; not required for meaning"),
    ("SFX-CHAR-002", "Noah", "Soft gasp / wonder", "Small breathy awe gasp, not fear", 2, 300, "+/-3%", "P2", "Voice", "Surprised pose and dialogue text"),
    ("SFX-CHAR-003", "Noah", "Laugh", "Warm short boyish chuckle", 3, 550, "+/-3%", "P3", "Voice", "Celebrate pose and result text"),
    ("SFX-CHAR-004", "Scribble", "Chirp", "Inky squeaky chirp with a bubbly bounce", 4, 220, "+/-4%", "P2", "Voice", "Portrait and speech bubble visible"),
    ("SFX-CHAR-005", "Scribble", "Soft sigh", "Tiny deflating squeak, sympathetic not sad", 2, 320, "+/-3%", "P3", "Voice", "Gentle expression and text"),
    ("SFX-CHAR-006", "Scribble", "Cheer", "Rising three-chirp cheer with sparkle", 3, 380, "+/-3%", "P2", "Voice", "Cheer pose and confetti/result"),
    ("SFX-CHAR-007", "Wren", "Hum", "Low steady sea-shanty hum, two notes", 3, 600, "+/-3%", "P3", "Voice", "Wren portrait and dialogue"),
    ("SFX-CHAR-008", "Quill", "Soft note", "Muted warm clarinet-like hum, courteous", 3, 520, "+/-2%", "P2", "Voice", "Quill portrait and dialogue"),
    ("SFX-CHAR-009", "Tock", "Tick-chirp", "Bright clockwork tick with a small metallic chirp", 3, 240, "+/-3%", "P2", "Voice", "Tock portrait and dialogue"),
    ("SFX-CHAR-010", "Lumi", "Glow-chime", "Sleepy two-note glass chime", 3, 480, "+/-3%", "P2", "Voice", "Lumi portrait and lantern glow"),
    ("SFX-CHAR-011", "Orin", "Whistle", "Breathy wooden flute whistle, three notes", 3, 620, "+/-2%", "P2", "Voice", "Orin portrait and flute pose"),
    ("SFX-CHAR-012", "Vale", "Ping", "Clean glassy two-tone ping", 3, 260, "+/-3%", "P2", "Voice", "Vale portrait and visor glint"),
    ("SFX-CHAR-013", "Nima", "Ring", "Small brass bangle jingle with soft hum", 3, 420, "+/-3%", "P2", "Voice", "Nima portrait and name-tag glow"),
    ("SFX-CHAR-014", "The Stray", "Rustle", "Patchwork cloth rustle with a shy paper squeak", 3, 300, "+/-3%", "P2", "Voice", "Stray portrait and crown tilt"),
    ("SFX-CHAR-015", "The First Line", "Breath", "Soft airy inhale-like shimmer with one gold note", 2, 700, "+/-2%", "P2", "Voice", "First Line portrait and dawn glow"),
]
for row in CHAR_SFX:
    add_sfx(*row)

AMB_SFX = [
    ("SFX-AMB-001", "Hub ambience", "Hub room tone", "Soft fire crackle, distant rain on glass and paper quiet, seamless loop", 1, 20000, "none", "P3", "SFX", "Room tone is atmosphere only; no meaning depends on it"),
    ("SFX-AMB-002", "World ambience", "Generic world air layer", "Low soft paper-air bed under every world theme, seamless loop", 1, 20000, "none", "P3", "SFX", "Atmosphere only; no meaning depends on it"),
    ("SFX-AMB-003", "Window ambience", "Rain and clock layer for hub and clocktower", "Gentle rain on window with a distant soft clock tick, seamless loop", 1, 20000, "none", "P3", "SFX", "Atmosphere only; no meaning depends on it"),
    ("SFX-AMB-004", "Press ambience", "Binding Press room tone", "Quiet paper rustle, soft wooden creak and distant kettle hum, seamless loop", 1, 20000, "none", "P3", "SFX", "Atmosphere only; no meaning depends on it"),
]
for row in AMB_SFX:
    add_sfx(*row)

SFX_BY_ID = {x["id"]: x for x in SFX}

MUSIC = [
    ("MUS-001", "The Marginalia (hub and menu theme)", "Hub, main menu, settings, collection", "Warm, curious, welcoming; felt piano, celesta, soft strings, upright bass", 72, "D major", "120000", "seamless loop", "1200 in / 800 out"),
    ("MUS-002", "Four Folds (Binding Press theme)", "Binding Press in all books", "Light, focused, tactile; pizzicato strings, marimba, paper percussion, soft clarinet", 84, "G major", "60000", "seamless loop", "800 in / 600 out"),
    ("MUS-003", "Fogbound Tide (WLD-01 theme)", "The Tidewright's Map, base layer", "Salty, hopeful, open; accordion pad, nylon guitar, low strings, soft fiddle", 76, "D dorian", "90000", "seamless loop", "1200 in / 800 out"),
    ("MUS-004", "Half Past Midnight (WLD-02 theme)", "The Clockwork Sparrow, base layer", "Tinkling, patient, slightly mischievous; celesta, brushed snare, music-box ticks, warm bass", 80, "A minor", "90000", "seamless loop", "1200 in / 800 out"),
    ("MUS-005", "Lanterns Asleep (WLD-03 theme)", "The Kingdom That Forgot Dreaming, base layer", "Hushed lullaby, wistful; harp, muted celesta, soft flute, warm pad", 72, "F major", "90000", "seamless loop", "1200 in / 800 out"),
    ("MUS-006", "Echo Orchard (WLD-04 theme)", "The Orchard of Echoes, base layer", "Bittersweet, autumn-warm; fingerpicked guitar, viola, soft glockenspiel echoes", 68, "G major", "90000", "seamless loop", "1200 in / 800 out"),
    ("MUS-007", "Glass Winter (WLD-05 theme)", "The City Under Glass, base layer", "Crystalline, paused, hopeful; glass marimba, airy synth pad, sparse piano, soft sub bass", 70, "E minor", "90000", "seamless loop", "1200 in / 800 out"),
    ("MUS-008", "Names in Lantern Light (WLD-06 theme)", "The Night Market of Lost Names, base layer", "Playful, bustling-but-gentle; oud-like plucks, hand percussion, clarinet, warm bass", 82, "C major", "90000", "seamless loop", "1200 in / 800 out"),
    ("MUS-009", "The Margin Hearth (WLD-07 theme)", "The Margin, base layer", "Patchwork warmth, gathering courage; upright piano, accordion, soft strings, hand drum", 74, "F major", "90000", "seamless loop", "1200 in / 800 out"),
    ("MUS-010", "First Line (WLD-08 theme)", "The Book of Noah, base layer", "Open, luminous, tender; solo piano, celesta, airy strings, soft horn swell", 78, "D major", "90000", "seamless loop", "1200 in / 800 out"),
    ("MUS-011", "Fogbound Tide — Heart Stem", "WLD-01 after third gate solved", "Adds fiddle melody, tambourine and brighter strings over MUS-003", 76, "D dorian", "90000", "seamless loop; same bar length as MUS-003", "400 in / 1200 out"),
    ("MUS-012", "Half Past Midnight — Heart Stem", "WLD-02 after third gate solved", "Adds music-box melody, gentle bell and brighter celesta over MUS-004", 80, "A minor", "90000", "seamless loop; same bar length as MUS-004", "400 in / 1200 out"),
    ("MUS-013", "Lanterns Asleep — Heart Stem", "WLD-03 after third gate solved", "Adds flute melody, harp arpeggios and soft choir pad over MUS-005", 72, "F major", "90000", "seamless loop; same bar length as MUS-005", "400 in / 1200 out"),
    ("MUS-014", "Echo Orchard — Heart Stem", "WLD-04 after third gate solved", "Adds viola melody, glockenspiel echoes and warmer guitar over MUS-006", 68, "G major", "90000", "seamless loop; same bar length as MUS-006", "400 in / 1200 out"),
    ("MUS-015", "Glass Winter — Heart Stem", "WLD-05 after third gate solved", "Adds glassy lead melody, soft strings and shimmer pad over MUS-007", 70, "E minor", "90000", "seamless loop; same bar length as MUS-007", "400 in / 1200 out"),
    ("MUS-016", "Names in Lantern Light — Heart Stem", "WLD-06 after third gate solved", "Adds clarinet melody, hand claps and bright plucks over MUS-008", 82, "C major", "90000", "seamless loop; same bar length as MUS-008", "400 in / 1200 out"),
    ("MUS-017", "The Margin Hearth — Heart Stem", "WLD-07 after third gate solved", "Adds piano melody, fuller strings and soft choir over MUS-009", 74, "F major", "90000", "seamless loop; same bar length as MUS-009", "400 in / 1200 out"),
    ("MUS-018", "First Line — Heart Stem", "WLD-08 after third gate solved", "Adds full piano melody, celesta and warm strings over MUS-010", 78, "D major", "90000", "seamless loop; same bar length as MUS-010", "400 in / 1200 out"),
    ("MUS-019", "A Story Remembers (restoration stinger)", "Book Restored screen and world payoff", "Lush short storybook chord phrase with celesta, strings and soft horn; resolves on the tonic", 76, "D major", "12000", "one-shot; resolves fully, no loop", "80 in / 800 out"),
    ("MUS-020", "The Library of Unwritten Worlds (post-game hub)", "Post-game hub and story atlas", "Full, proud, warm; full strings, piano, clarinet melody, celesta and soft percussion", 96, "D major", "90000", "seamless loop", "1200 in / 800 out"),
    ("MUS-021", "Every Unfinished Story (epilogue and credits)", "Finale result and credits", "Gentle, grateful, complete; piano, strings, celesta, soft horn, wordless pad", 72, "G major", "100000", "seamless loop", "1000 in / 2000 out"),
    ("MUS-022", "The Silence at the Door (tension layer)", "Quill appearances and Silence moments only, low in mix", "Quiet low strings, soft glass harmonics, no percussion, no dissonant screech", 60, "C minor", "60000", "seamless loop", "1500 in / 1500 out"),
]
MUSIC_ROWS = [{"id": m[0], "name": m[1], "when": m[2], "mood": m[3], "bpm": m[4], "key": m[5], "length_ms": m[6], "loop": m[7], "fade": m[8]} for m in MUSIC]

HAPTICS = [
    ("HAP-001", "Leaf pick and button press", "Single light tap", "Light (0.35)", "iOS Taptic Light, Android vibration API light, haptics-capable controllers; silent where unsupported", "Settings > Haptics independent toggle; all cues have visual feedback"),
    ("HAP-002", "Productive merge", "Double soft pulse, 60 ms apart", "Light-medium (0.50)", "iOS Taptic Medium, Android light medium, haptics-capable controllers", "Settings > Haptics; visual merge animation always plays"),
    ("HAP-003", "Page bind", "One medium tap followed by a tiny rising tick", "Medium (0.60)", "iOS Taptic Medium, Android medium, haptics-capable controllers", "Settings > Haptics; slot check seal always visible"),
    ("HAP-004", "Weave correct, star earned, unlock", "Three-part soft rise, 80 ms spacing", "Medium (0.65)", "iOS Taptic Medium, Android medium, haptics-capable controllers", "Settings > Haptics; gold cord, star shape and check seal visible"),
    ("HAP-005", "Gate or world restoration", "Long soft swell with two gentle pulses", "Strong (0.80)", "iOS Taptic Strong, Android strong, haptics-capable controllers", "Settings > Haptics; restored overlay and colour change visible"),
    ("HAP-006", "Shop room restored", "Warm double pulse", "Medium (0.65)", "iOS Taptic Medium, Android medium, haptics-capable controllers", "Settings > Haptics; room reveal animation and slot check visible"),
]

FONTS = [
    ("AST-FONT-001", "Fraunces", "Display serif for titles, chapter names and wordmark", "SIL Open Font License 1.1; Google Fonts; licence proof stored at bootstrap", "Variable font TTF, weights 400/600/700, woff2 for any web reference, Latin subset", "Titles, chapter names, headings, wordmark"),
    ("AST-FONT-002", "Atkinson Hyperlegible", "High-legibility body and UI font", "SIL Open Font License 1.1; Braille Institute; licence proof stored at bootstrap", "TTF, regular/bold/italic, Latin subset; fallback Segoe UI and system sans", "Body, buttons, captions, labels, numbers"),
]

SOURCE_ONLY = [
    ("AST-FONT-001", "Fraunces", "Font", "SIL OFL 1.1 — Google Fonts; see release-legal licence register", "Variable TTF; display sizes 44-72 px at 1080p", "All display text", "Source only — no prompt"),
    ("AST-FONT-002", "Atkinson Hyperlegible", "Font", "SIL OFL 1.1 — Braille Institute; see release-legal licence register", "TTF regular/bold/italic; body 22-33 px at 1080p", "All body, button and caption text", "Source only — no prompt"),
]
for i, (w, label, purpose) in enumerate([
    ("WLD-01", "The Tidewright's Map — Bindery merge and first page bind", "Screenshot 1 composition"),
    ("WLD-02", "The Clockwork Sparrow — Story Weave at the sparrow perch", "Screenshot 2 composition"),
    ("WLD-03", "The Kingdom That Forgot Dreaming — restored castle reveal", "Screenshot 3 composition"),
    ("WLD-05", "The City Under Glass — two-page final weave", "Screenshot 4 composition"),
    ("WLD-07", "The Margin — patchwork refuge restored with rescued doors", "Screenshot 5 composition"),
    ("HUB", "The Library of Unwritten Worlds — restored shop with all eight covers", "Screenshot 6 composition"),
], start=1):
    SOURCE_ONLY.append((f"AST-SHOT-{i:03d}", f"Store screenshot {i}", "Screenshot", "Captured from the real local build at 1920x1080; no generated frames", "1920x1080 PNG, 16:9, 6-image set, caption overlay added in layout tool", purpose, "Source only — capture from build; no prompt"))
SOURCE_ONLY.append(("AST-VIDEO-001", "Preview video 30 s", "Video", "Captured from real build; edited locally with licensed music MUS-003; no third-party footage", "1920x1080 MP4, 30 s, H.264, stereo -16 LUFS", "Google Play optional preview, App Store preview optional, Steam trailer", "Source only — capture/edit; no prompt"))

# ---------------------------------------------------------------------------
# Helper views
# ---------------------------------------------------------------------------
def generated_assets() -> list[dict]:
    """One row per generated visual output (base AST assets, expanded into UI states)."""
    rows = []
    for asset in ASSETS:
        variants = asset["variants"]
        if asset["asset_id"].startswith("AST-UI-") and len(variants) > 1:
            for v in variants:
                rows.append({"asset": asset, "variant": v, "output_id": f"{asset['asset_id']}-{v.replace(' ', '_')}"})
        else:
            if asset["asset_id"].startswith("AST-UI-"):
                v = variants[0]
                rows.append({"asset": asset, "variant": v, "output_id": f"{asset['asset_id']}-{v.replace(' ', '_')}"})
            else:
                rows.append({"asset": asset, "variant": variants[0], "output_id": asset["asset_id"]})
    return rows


def sfx_variants() -> list[dict]:
    rows = []
    for s in SFX:
        for n in range(1, s["variants"] + 1):
            rows.append({"sfx": s, "variant": n, "output_id": f"{s['id']}-v{n}"})
    return rows


def generated_anim_sheets() -> list[dict]:
    return [x for x in ANIMS if x["generated"]]


def procedural_anims() -> list[dict]:
    return [x for x in ANIMS if not x["generated"]]


if __name__ == "__main__":
    ga = generated_assets()
    sv = sfx_variants()
    sheets = generated_anim_sheets()
    print("assets", len(ASSETS), "generated visual", len(ga), "sheets", len(sheets), "anims", len(ANIMS), "sfx base", len(SFX), "sfx outputs", len(sv), "music", len(MUSIC_ROWS), "source-only", len(SOURCE_ONLY))
