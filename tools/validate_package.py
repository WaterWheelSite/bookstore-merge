#!/usr/bin/env python3
"""Validate the complete Bookstore Merge design package (standard library only)."""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify_books  # noqa: E402
import simulate_economy  # noqa: E402
import build_test_notes  # noqa: E402
import spec_data as S  # noqa: E402

ERRORS: list[str] = []
CHECKS = 0


def ok(cond: bool, msg: str) -> None:
    global CHECKS
    CHECKS += 1
    if not cond:
        ERRORS.append(msg)


def read(rel: str) -> str:
    return (BASE / rel).read_text(encoding="utf-8")


def data(rel: str):
    return json.loads(read(rel))


def rows_md(text: str, prefix: str) -> list[str]:
    return [line for line in text.splitlines() if re.match(rf"^\| `?{re.escape(prefix)}-\d", line)]


def first_col(line: str) -> str | None:
    m = re.match(r"^\| `([^`]+)` \|", line)
    return m.group(1) if m else None


def expand_tests(text: str) -> set[str]:
    found = set(re.findall(r"TC-[A-Z0-9]+-\d{3}", text))
    for area, a, b in re.findall(r"TC-([A-Z0-9]+)-(\d{3})\.\.(?:TC-[A-Z0-9]+-)?(\d{3})", text):
        found.update(f"TC-{area}-{n:03d}" for n in range(int(a), int(b) + 1))
    return found


# ---------------------------------------------------------------------------
# Files
# ---------------------------------------------------------------------------
REQUIRED = [
    "GAME-DESIGN.md", "PROGRESS.md", "profile.md", "module-activation.md", "reuse-register.csv",
    "mechanics.md", "reward-map.md", "ethics-audit.md", "test-notes.md", "screens-and-ui.md",
    "levels.md", "narrative.md", "economy.md", "art-assets.md", "animation-audio.md",
    "technical-plan.md", "accessibility-localization.md", "release-legal.md", "asset-engine.md",
    "deliverable-manifest.md", "data/books.json", "data/asset-register.csv", "data/spec.json",
    "registers/requirements.md", "registers/id-registry.md", "registers/assumptions.md",
    "registers/decision-log.md", "registers/open-questions.md", "registers/risk-register.md",
    "registers/policy-register.md", "registers/traceability.csv",
]
for rel in REQUIRED:
    p = BASE / rel
    ok(p.is_file() and p.stat().st_size > 0, f"missing or empty required file: {rel}")
ok((ROOT / "README.md").is_file() and (ROOT / "README.md").stat().st_size > 0, "missing README.md")

NA_FILES = ["simulation.md", "ai-procedural.md", "monetization.md", "retention.md", "analytics-privacy.md"]
for rel in NA_FILES:
    ok(not (BASE / rel).exists(), f"N/A deliverable should not exist: {rel}")

# ---------------------------------------------------------------------------
# Registers and counts
# ---------------------------------------------------------------------------
counts_expected = {"REQ": 32, "ASM": 22, "DEC": 22, "OQ": 15, "RSK": 15, "POL": 14, "ETH": 34, "DM": 25, "SCR": 21, "DEL": 37}
reg_texts = {
    "REQ": read("registers/requirements.md"), "ASM": read("registers/assumptions.md"),
    "DEC": read("registers/decision-log.md"), "OQ": read("registers/open-questions.md"),
    "RSK": read("registers/risk-register.md"), "POL": read("registers/policy-register.md"),
    "ETH": read("ethics-audit.md"), "DM": read("reward-map.md"), "DEL": read("deliverable-manifest.md"),
}
for prefix, expected in counts_expected.items():
    if prefix == "SCR":
        got = len(set(re.findall(r"SCR-[A-Z]+-\d{2}", read("screens-and-ui.md"))))
    elif prefix == "DM":
        got = len(rows_md(reg_texts[prefix], "DM"))
    else:
        got = len(rows_md(reg_texts[prefix], prefix))
    ok(got == expected, f"{prefix} count expected {expected}, got {got}")

for prefix, rel in [("REQ", "registers/requirements.md"), ("ASM", "registers/assumptions.md"), ("DEC", "registers/decision-log.md"),
                    ("OQ", "registers/open-questions.md"), ("RSK", "registers/risk-register.md"), ("POL", "registers/policy-register.md"),
                    ("ETH", "ethics-audit.md"), ("DM", "reward-map.md")]:
    ids = [first_col(line) for line in rows_md(reg_texts[prefix], prefix)]
    ok(len(ids) == len(set(ids)), f"duplicate IDs in {rel}")

eth_rows = rows_md(reg_texts["ETH"], "ETH")
ok(all("| PASS |" in line for line in eth_rows), "some ETH row is not PASS")
eq_seen = set(re.findall(r"(?<![A-Z])EQ-(\d{2})(?!\d)", "\n".join(eth_rows)))
ok(eq_seen == {f"{i:02d}" for i in range(1, 22)}, f"ethics audit EQ coverage mismatch: missing {sorted({f'{i:02d}' for i in range(1,22)} - eq_seen)}")
ok("0 open FIX" in reg_texts["ETH"], "ethics audit must state 0 open FIX")
ok("Thank You Test" in reg_texts["ETH"], "ethics audit missing Thank You Test")

# Reuse register
reuse_rows = list(csv.DictReader((BASE / "reuse-register.csv").open(encoding="utf-8", newline="")))
ok(len(reuse_rows) == 25, f"reuse rows expected 25, got {len(reuse_rows)}")
ok(all(r["decision"] in {"REUSE", "CONFIGURE", "COMPOSE", "EXTEND", "NEW", "REBUILD"} for r in reuse_rows), "invalid reuse decision value")
COMPONENTS = {r["component_id"] for r in reuse_rows}
ok(len(COMPONENTS) == 25, "duplicate reuse component IDs")

# Manifest
ok("N/A — reason" in reg_texts["DEL"], "manifest must contain N/A rows with reason")
manifest_rows = rows_md(reg_texts["DEL"], "DEL")
ok(len(manifest_rows) == 37, f"manifest rows expected 37, got {len(manifest_rows)}")
ok(sum(1 for line in manifest_rows if "| N/A — " in line) == 5, "manifest must have 5 N/A rows")
ok(all("| Written |" in line or "| N/A — " in line for line in manifest_rows), "manifest has non-Written/non-N/A row")

# ---------------------------------------------------------------------------
# Content validation: books + economy simulator
# ---------------------------------------------------------------------------
try:
    book_result = verify_books.verify()
    ok(book_result["books"] == 8 and book_result["pages"] == 32 and book_result["gates"] == 24, "book validator headline counts mismatch")
    ok(book_result["fragments"] == 108, "book validator fragment count mismatch")
except Exception as exc:  # noqa: BLE001
    ok(False, f"verify_books failed: {exc}")

sim = simulate_economy.simulate()
ok(sim["negative"] == 0 and sim["softlocks"] == 0 and sim["duplicates"] == 0 and not sim["failures"], f"economy simulator failed: {sim['failures'][:2]}")
ok(sim["runs"] == 10_000, "economy simulator runs must be 10,000")

# ---------------------------------------------------------------------------
# Narrative, test cases, requirements refs
# ---------------------------------------------------------------------------
narr = read("narrative.md")
stb_delivery = narr.split("## 4. Story delivery table")[1].split("### 4.1")[0]
stb_rows = rows_md(stb_delivery, "STB")
ok(len(stb_rows) == 28, f"narrative delivery rows expected 28, got {len(stb_rows)}")
for line in stb_rows:
    cells = [c.strip() for c in line.strip("|").split("|")]
    ok(len(cells) >= 7, f"malformed story row: {line[:60]}")
    text = cells[3]
    ok(text.count("\" / \"") == 1 or "Options:" in text, f"story row should contain two lines: {cells[0]}")
ok("N/A — no daily system" not in narr, "narrative unexpected")

test_md = read("test-notes.md")
test_rows = re.findall(r"^\| `(TC-[A-Z0-9]+-\d{3})` \|", test_md, re.M)
ok(len(test_rows) == 100, f"TC count expected 100, got {len(test_rows)}")
ok(len(set(test_rows)) == 100, "duplicate TC IDs")
test_set = set(test_rows)
ok(len(build_test_notes.CASES) == 100 and {c["id"] for c in build_test_notes.CASES} == test_set, "test-notes rows and generator mismatch")
for area, expected in build_test_notes.EXPECTED.items():
    got = len([t for t in test_rows if t.startswith(f"TC-{area}-")])
    ok(got == expected, f"TC-{area} count expected {expected}, got {got}")
req_md = read("registers/requirements.md")
ok(not (expand_tests(req_md) - test_set), f"requirements reference unknown tests: {sorted(expand_tests(req_md) - test_set)}")
ok(expand_tests(req_md) >= test_set - {t for t in test_set if not any(t in line for line in rows_md(test_md, "TC"))}, "unreachable")
# every test must be referenced by at least one requirement row
all_req_tests = expand_tests(req_md)
ok(all_req_tests >= test_set, f"tests not referenced by requirements: {sorted(test_set - all_req_tests)}")

# ---------------------------------------------------------------------------
# Spec, assets, animation/audio
# ---------------------------------------------------------------------------
spec = data("data/spec.json")
expected_counts = {"assets": 206, "generated_visual": 248, "anim_sheets": 25, "anims_total": 159, "procedural_anims": 134,
                   "sfx_bases": 53, "sfx_outputs": 132, "music": 22, "haptics": 6, "source_only": 9, "generated_prompt_outputs": 427}
for k, v in expected_counts.items():
    ok(spec["counts"].get(k) == v, f"spec count {k} expected {v}, got {spec['counts'].get(k)}")

asset_rows = list(csv.DictReader((BASE / "data" / "asset-register.csv").open(encoding="utf-8", newline="")))
ok(len(asset_rows) == 206, f"asset-register rows expected 206, got {len(asset_rows)}")
asset_cols = ["asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot",
              "import_settings", "variants", "licence", "source", "generation_prompt", "acceptance_check", "mesh", "rig", "lod",
              "collision", "materials_or_textures", "slicing_or_atlas", "sorting_or_occlusion", "status"]
for row in asset_rows:
    for col in asset_cols:
        ok(bool((row.get(col) or "").strip()), f"{row.get('asset_id')}: empty asset register field {col}")
    ok(row["mesh"].startswith("N/A — "), f"{row['asset_id']}: mesh must be N/A — 2D sprite")
asset_ids = [r["asset_id"] for r in asset_rows]
ok(len(asset_ids) == len(set(asset_ids)) == 206, "duplicate asset IDs")
ok(set(asset_ids) == set(spec["asset_ids"]), "asset-register IDs do not match spec.json")

for family, expected in [("AST-UI", 60), ("AST-HUB", 11), ("AST-WORLD", 40), ("AST-CHAR", 12), ("AST-OBJ", 61), ("AST-VFX", 12), ("AST-STORE", 10)]:
    ok(len([a for a in asset_ids if a.startswith(family)]) == expected, f"{family} count expected {expected}")

anim_md = read("animation-audio.md")
anm_rows = re.findall(r"^\| `(ANM-[A-Z]+-\d{3})` \|", anim_md, re.M)
ok(len(anm_rows) == 159 and len(set(anm_rows)) == 159, f"ANM rows expected 159, got {len(anm_rows)}")
ok(set(anm_rows) == set(spec["anim_ids"]), "ANM rows mismatch spec.json")
sfx_base_rows = re.findall(r"^\| `(SFX-[A-Z]+-\d{3})` \|", anim_md, re.M)
ok(len(sfx_base_rows) == 53 and set(sfx_base_rows) == set(spec["sfx_base_ids"]), f"SFX base rows mismatch: {len(sfx_base_rows)}")
mus_rows = re.findall(r"^\| `(MUS-\d{3})` \|", anim_md, re.M)
ok(len(mus_rows) == 22 and set(mus_rows) == set(spec["music_ids"]), f"MUS rows mismatch: {len(mus_rows)}")
hap_rows = re.findall(r"^\| `(HAP-\d{3})` \|", anim_md, re.M)
ok(len(hap_rows) == 6 and set(hap_rows) == set(spec["haptic_ids"]), f"HAP rows mismatch: {len(hap_rows)}")

# ---------------------------------------------------------------------------
# Asset engine prompt coverage
# ---------------------------------------------------------------------------
engine = read("asset-engine.md")
engine_rows = [line for line in engine.splitlines() if re.match(r"^\| `(?:AST|ANM|SFX|MUS)-[A-Za-z0-9_-]+` \|", line)]
engine_ids = [first_col(line) for line in engine_rows]
ok(all(engine_ids), "asset-engine has a table row without a backticked first-column ID")
ok(len(engine_ids) == len(set(engine_ids)), "duplicate IDs across asset-engine tables")
engine_first = set(engine_ids)

expected_generated = set(spec["generated_visual_ids"]) | set(spec["sheet_anim_ids"]) | set(spec["sfx_output_ids"]) | set(spec["music_ids"])
ok(len(expected_generated) == 427, f"expected generated ID set size {len(expected_generated)}")
ok(expected_generated <= engine_first, f"missing generated prompt rows: {sorted(expected_generated - engine_first)[:8]}")
ok(set(spec["procedural_anim_ids"]) <= engine_first, f"missing procedural ANM source-only rows: {sorted(set(spec['procedural_anim_ids']) - engine_first)[:8]}")
ok(set(spec["source_only_ids"]) <= engine_first, f"missing source-only rows: {sorted(set(spec['source_only_ids']) - engine_first)[:8]}")
ok(len(expected_generated | set(spec["procedural_anim_ids"]) | set(spec["source_only_ids"])) == 570, "engine coverage union should be 570")
ok(len(engine_first) == 570, f"asset-engine rows expected 570 (427 generated + 134 procedural + 9 source-only), got {len(engine_first)}")

# Prompt quality per generated row
by_id = {}
for line in engine_rows:
    by_id[first_col(line)] = line
for gid in sorted(expected_generated):
    line = by_id.get(gid, "")
    cells = [c.strip() for c in line.strip("|").split("|")]
    ok(len(cells) >= 9, f"{gid}: row lacks 9 columns")
    if len(cells) >= 9:
        prompt, negative, acceptance = cells[6], cells[7], cells[8]
        ok(bool(negative) and bool(acceptance), f"{gid}: empty negative/acceptance")
        if gid.startswith(("AST-", "ANM-CHAR-")):
            for token in ["2.5D", "top-left", "#243047", "4 px"]:
                ok(token in prompt, f"{gid}: visual prompt missing token {token}")
        elif gid.startswith("SFX-"):
            for token in ["-16 LUFS", "48 kHz", "Exclude:"]:
                ok(token in prompt, f"{gid}: SFX prompt missing token {token}")
        elif gid.startswith("MUS-"):
            for token in ["-16 LUFS", "BPM", "Exclude:"]:
                ok(token in prompt, f"{gid}: music prompt missing token {token}")
for phrase in ["Coverage result: PASS — zero missing prompts", "Generated outputs: **427**", "Missing assets | 0", "Prompt check failures | 0"]:
    ok(phrase in engine, f"asset-engine missing required phrase: {phrase}")

# ---------------------------------------------------------------------------
# Screens
# ---------------------------------------------------------------------------
scr_md = read("screens-and-ui.md")
scr_ids = set(re.findall(r"SCR-[A-Z]+-\d{2}", scr_md))
expected_screens = {"SCR-BOOT-01", "SCR-MENU-01", "SCR-HUB-01", "SCR-HUB-02", "SCR-HUB-03", "SCR-HUB-04", "SCR-BIND-01", "SCR-BIND-02",
                    "SCR-BIND-03", "SCR-WORLD-01", "SCR-WORLD-02", "SCR-WORLD-03", "SCR-WORLD-04", "SCR-WORLD-05", "SCR-RESULT-01",
                    "SCR-RESULT-02", "SCR-SYS-01", "SCR-SYS-02", "SCR-SYS-03", "SCR-SYS-04", "SCR-SYS-05"}
ok(scr_ids == expected_screens, f"screen ID set mismatch: extra {sorted(scr_ids - expected_screens)} missing {sorted(expected_screens - scr_ids)}")
for sid in sorted(expected_screens):
    ok(f"### 2." in scr_md and f"`{sid}`" in scr_md, f"screen section missing {sid}")
screen_spec_rows = len(re.findall(r"^\| Screen ID \| `SCR-", scr_md, re.M))
ok(screen_spec_rows == 21, f"screen spec tables expected 21, got {screen_spec_rows}")

# ---------------------------------------------------------------------------
# Traceability
# ---------------------------------------------------------------------------
trace_rows = list(csv.DictReader((BASE / "registers" / "traceability.csv").open(encoding="utf-8", newline="")))
ok(len(trace_rows) == 870, f"traceability rows expected 870, got {len(trace_rows)}")
valid_systems = {f"SYS-{x}" for x in ["INPUT-01", "CONTENT-01", "PRESS-01", "HINT-01", "WEAVE-01", "WORLD-01", "PROG-01", "SAVE-01",
                                       "UI-01", "TUT-01", "ANIM-01", "AUDIO-01", "A11Y-01", "LOC-01", "ERROR-01", "BUILD-01"]}
req_ids = {first_col(line) for line in rows_md(req_md, "REQ")}
for r in trace_rows:
    eid = f"{r['entity_type']}/{r['entity_id']}"
    for col in ["requirement_id", "design_id", "system_id", "component_id", "asset_or_data_id", "test_id", "status", "evidence"]:
        ok(bool((r.get(col) or "").strip()), f"traceability {eid}: empty {col}")
    for tok in re.findall(r"REQ-\d{3}", r["requirement_id"]):
        ok(tok in req_ids, f"traceability {eid}: unknown requirement {tok}")
    for tok in re.findall(r"SYS-[A-Z]+-\d{2}", r["system_id"]):
        ok(tok in valid_systems, f"traceability {eid}: unknown system {tok}")
    for tok in r["component_id"].split(";"):
        ok(tok.strip() in COMPONENTS, f"traceability {eid}: unknown component {tok}")
    for tok in expand_tests(r["test_id"]):
        ok(tok in test_set, f"traceability {eid}: unknown test {tok}")

tr_by_type = Counter(r["entity_type"] for r in trace_rows)
for etype, eid_prefix, expected in [("requirement", "REQ", 32), ("test", "TC", 100), ("screen", "SCR", 21), ("book", "BOOK", 8),
                                    ("chapter", "CH", 4), ("page", "PAGE", 32), ("weave_gate", "WEAVE", 24), ("character", "CH", 12),
                                    ("story_beat", "STB", 28), ("reward", "DM", 25), ("animation", "ANM", 159), ("sfx", "SFX", 53),
                                    ("music", "MUS", 22), ("haptic", "HAP", 6), ("asset", "AST", 206), ("policy", "POL", 14), ("ethics", "ETH", 34)]:
    got = tr_by_type.get(etype, 0)
    ok(got == expected, f"traceability type {etype} expected {expected}, got {got}")
ok({r["entity_id"] for r in trace_rows if r["entity_type"] == "asset"} == set(asset_ids), "traceability asset coverage mismatch")
ok({r["entity_id"] for r in trace_rows if r["entity_type"] == "animation"} == set(anm_rows), "traceability animation coverage mismatch")
ok({r["entity_id"] for r in trace_rows if r["entity_type"] == "requirement"} == req_ids, "traceability requirement coverage mismatch")

# ---------------------------------------------------------------------------
# Required phrases / forbidden placeholders
# ---------------------------------------------------------------------------
for rel, phrases in {
    "asset-engine.md": ["Coverage result: PASS — zero missing prompts", "Generated outputs: **427**"],
    "ethics-audit.md": ["0 open FIX", "Thank You Test"],
    "test-notes.md": ["HOLD — awaiting prototype test results", "HOLD — verification pending", "100 test cases"],
    "PROGRESS.md": ["one-go", "PASS — zero missing prompts", "HOLD — awaiting prototype test results", "10,000 sessions"],
    "GAME-DESIGN.md": ["HOLD — awaiting prototype test results", "HOLD — verification pending", "427 generated outputs", "870", "100 test cases"],
    "README.md": ["427 generated-output prompts", "HOLD — awaiting prototype test results", "WaterWheelSite"],
    "module-activation.md": ["18 / 5 / 0"],
}.items():
    text = read(rel) if rel != "README.md" else (ROOT / "README.md").read_text(encoding="utf-8")
    for ph in phrases:
        ok(ph in text, f"{rel}: expected phrase missing: {ph}")

for rel in REQUIRED:
    if rel.endswith((".md", ".csv")):
        text = read(rel)
        for bad in ["TBD", "TODO", "FIXME", "Lorem ipsum"]:
            ok(bad not in text, f"{rel}: forbidden placeholder token '{bad}'")
        ok("? no" not in text and "? no —" not in text, f"{rel}: editing artifact '? no' found")
        ok("GAME-SA V" not in text, f"{rel}: malformed component ID artifact")
        ok("ANL_" not in text, f"{rel}: malformed analytics ID artifact")

# Also validate root README/tool files for placeholders (excluding code tokens)
for rel in ["README.md", "tools/build_levels_doc.py", "tools/build_assets.py", "tools/build_master.py", "tools/build_test_notes.py",
            "tools/build_traceability.py", "tools/build_registers.py", "tools/verify_books.py",
            "tools/simulate_economy.py", "tools/spec_data.py"]:
    text = (ROOT / rel).read_text(encoding="utf-8")
    for bad in ["TODO", "FIXME", "Lorem ipsum"]:
        ok(bad not in text, f"{rel}: forbidden placeholder token '{bad}'")

# Cross-document headline numbers
for rel in ["GAME-DESIGN.md", "PROGRESS.md", "deliverable-manifest.md"]:
    t = read(rel)
    ok("427" in t, f"{rel}: 427 prompt count not mentioned")
    ok("206" in t, f"{rel}: 206 asset count not mentioned")
    ok("100" in t, f"{rel}: 100 test count not mentioned")

if ERRORS:
    print(f"FAIL — {len(ERRORS)} error(s) out of {CHECKS} checks")
    for e in ERRORS:
        print("  -", e)
    sys.exit(1)
print(f"PASS — {CHECKS} checks across {len(REQUIRED)} package files + README/tools")
print("  REQ 32 · ASM 22 · DEC 22 · OQ 15 · RSK 15 · POL 14 · ETH 34 · TC 100 · DM 25 · reuse 25")
print("  Books 8 (32 pages, 24 gates, 108 fragments) · Screens 21 · Story beats 28 · Assets 206 · ANM 159 · SFX 53/132 · MUS 22 · HAP 6")
print("  Asset engine: 427 generated prompts + 9 source-only + 134 procedural = 570 rows; traceability 870 rows; economy simulator 10,000 sessions PASS")
print("  Gate 4: HOLD — awaiting prototype test results · Gate 6: HOLD — verification pending")
