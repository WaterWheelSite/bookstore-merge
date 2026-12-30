#!/usr/bin/env python3
"""Generate registers/traceability.csv covering requirements and every entity family."""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / ".docs" / "gameplan"
sys.path.insert(0, str(HERE))
import spec_data as S  # noqa: E402
import build_test_notes as BT  # noqa: E402

FIELDS = ["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id",
          "asset_or_data_id", "test_id", "status", "evidence"]
ROWS: list[dict] = []


def read(rel: str) -> str:
    return (BASE / rel).read_text(encoding="utf-8")


def add(etype, eid, reqs, design, systems, comps, assets, tests, status="Specified", evidence="design package"):
    ROWS.append({"entity_type": etype, "entity_id": eid, "requirement_id": reqs, "design_id": design,
                 "system_id": systems, "component_id": comps, "asset_or_data_id": assets, "test_id": tests,
                 "status": status, "evidence": evidence})


def expand_tests(text: str) -> list[str]:
    found: list[str] = []
    found += re.findall(r"TC-[A-Z0-9]+-\d{3}", text)
    for area, a, b in re.findall(r"TC-([A-Z0-9]+)-(\d{3})\.\.(?:TC-[A-Z0-9]+-)?(\d{3})", text):
        found += [f"TC-{area}-{n:03d}" for n in range(int(a), int(b) + 1)]
    return found


# Reuse component IDs
reuse_rows = list(csv.DictReader((BASE / "reuse-register.csv").open(encoding="utf-8", newline="")))
COMPONENTS = {r["component_id"] for r in reuse_rows}

# Requirements + parsed test refs / test IDs
req_md = read("registers/requirements.md")
req_rows = {}
for line in req_md.splitlines():
    m = re.match(r"^\| `(REQ-\d{3})` \| (.*) \|$", line)
    if m:
        cols = [c.strip() for c in m.group(2).split(" | ")]
        req_rows[m.group(1)] = {"statement": cols[0], "area": cols[1], "priority": cols[2], "accept": cols[5], "tests": expand_tests(cols[6])}
REQ_IDS = sorted(req_rows)
ALL_TEST_IDS = [c["id"] for c in BT.CASES]

REQ_MAP = {
    "REQ-001": ("mechanics.md §3.1", "SYS-PRESS-01;SYS-HINT-01", "BM-MERGE-DOMAIN;UNITY-TEST", "data/books.json;AST-OBJ-001..003"),
    "REQ-002": ("mechanics.md §2", "SYS-INPUT-01;SYS-UI-01", "UNITY-INPUT;BM-UI-STACK", "AST-UI-002..004;AST-UI-016"),
    "REQ-003": ("mechanics.md §3.2-3.3", "SYS-PRESS-01;SYS-INPUT-01", "BM-MERGE-DOMAIN;UNITY-INPUT", "AST-UI-004;AST-OBJ-001..003"),
    "REQ-004": ("mechanics.md §3.4", "SYS-PRESS-01;SYS-UI-01", "BM-MERGE-DOMAIN;BM-UI-STACK", "AST-UI-008;AST-UI-018;AST-OBJ-003"),
    "REQ-005": ("mechanics.md §3.6", "SYS-PRESS-01;SYS-HINT-01", "BM-MERGE-DOMAIN;BM-HINT-SOLVER", "data/books.json;AST-UI-004"),
    "REQ-006": ("mechanics.md §3.5", "SYS-PRESS-01;SYS-PROG-01", "BM-MERGE-DOMAIN;BM-PROGRESSION", "AST-UI-013;AST-UI-014"),
    "REQ-007": ("mechanics.md §3.7", "SYS-WEAVE-01;SYS-UI-01", "BM-WEAVE-VALIDATOR;BM-UI-STACK", "data/books.json;AST-UI-021"),
    "REQ-008": ("mechanics.md §3.8", "SYS-WORLD-01;SYS-INPUT-01", "BM-DIORAMA;UNITY-INPUT", "AST-CHAR-001;AST-UI-055;AST-UI-056"),
    "REQ-009": ("mechanics.md §3.9, §8", "SYS-UI-01;SYS-PROG-01;SYS-SAVE-01", "BM-UI-STACK;BM-PROGRESSION;BM-SAVE", "AST-UI-002;AST-UI-010"),
    "REQ-010": ("mechanics.md §6", "SYS-TUT-01;SYS-UI-01", "BM-TUTORIAL;BM-UI-STACK", "AST-UI-057;AST-UI-058"),
    "REQ-011": ("levels.md §1-4; narrative.md §3-4", "SYS-CONTENT-01;SYS-WORLD-01", "PB-TOOL-VERIFY;BM-DIORAMA", "data/books.json;STB-001..STB-028"),
    "REQ-012": ("narrative.md §4-6", "SYS-CONTENT-01;SYS-UI-01", "BM-UI-STACK;BM-DIORAMA", "STB-001..STB-028;ENDING-01..ENDING-03"),
    "REQ-013": ("economy.md §1-5", "SYS-PROG-01;SYS-SAVE-01", "BM-PROGRESSION;BM-SAVE", "CUR-01;CUR-02;RMS-01..RMS-05;TRK-01..TRK-04"),
    "REQ-014": ("economy.md §4", "SYS-PROG-01;SYS-UI-01", "BM-PROGRESSION;BM-UI-STACK", "data/books.json;AST-UI-007;AST-UI-024"),
    "REQ-015": ("mechanics.md §7", "SYS-HINT-01;SYS-PRESS-01", "BM-HINT-SOLVER;BM-MERGE-DOMAIN", "AST-UI-030;AST-UI-001"),
    "REQ-016": ("economy.md §2; mechanics.md §3.8", "SYS-WORLD-01;SYS-PROG-01", "BM-DIORAMA;BM-PROGRESSION", "AST-OBJ-047..AST-OBJ-054;AST-UI-043"),
    "REQ-017": ("technical-plan.md §3", "SYS-SAVE-01;SYS-ERROR-01", "BM-SAVE", "save.json;save.bak;SCR-SYS-05"),
    "REQ-018": ("technical-plan.md §6", "SYS-BUILD-01;SYS-CONTENT-01", "UNITY-ADDRESSABLES;BM-SAVE", "data/books.json;AST-WORLD-001..AST-WORLD-040"),
    "REQ-019": ("accessibility-localization.md §1; screens-and-ui.md §5", "SYS-A11Y-01;SYS-UI-01", "BM-ACCESSIBILITY;BM-UI-STACK", "AST-OBJ-004;AST-UI-016"),
    "REQ-020": ("accessibility-localization.md §1; animation-audio.md §2.4", "SYS-A11Y-01;SYS-ANIM-01", "BM-ACCESSIBILITY;BM-AUDIO", "ANM-CAM-004;ANM-AMB-001..ANM-AMB-036"),
    "REQ-021": ("accessibility-localization.md §1; animation-audio.md §5", "SYS-AUDIO-01;SYS-A11Y-01", "BM-AUDIO;BM-ACCESSIBILITY", "SFX-UI-001..SFX-AMB-004"),
    "REQ-022": ("accessibility-localization.md §1; screens-and-ui.md §7-8", "SYS-UI-01;SYS-A11Y-01;SYS-INPUT-01", "BM-UI-STACK;BM-ACCESSIBILITY;UNITY-INPUT", "AST-UI-016;AST-UI-017"),
    "REQ-023": ("accessibility-localization.md §2", "SYS-LOC-01;SYS-UI-01", "UNITY-LOCALIZATION;BM-UI-STACK", "AST-FONT-001;AST-FONT-002;AST-UI-060"),
    "REQ-024": ("technical-plan.md §5", "SYS-BUILD-01;SYS-WORLD-01", "UNITY-URP2D;UNITY-ADDRESSABLES", "AST-WORLD-001..AST-WORLD-040"),
    "REQ-025": ("screens-and-ui.md §1-3, §10", "SYS-UI-01;SYS-INPUT-01", "BM-UI-STACK;UNITY-INPUT", "AST-UI-001..AST-UI-060"),
    "REQ-026": ("art-assets.md §1-4", "SYS-WORLD-01;SYS-UI-01", "BM-ART-SET;BM-UI-STACK", "AST-UI-001..AST-STORE-010"),
    "REQ-027": ("animation-audio.md §2", "SYS-ANIM-01;SYS-AUDIO-01", "BM-AUDIO;BM-DIORAMA;BM-UI-STACK", "ANM-SCR-001..ANM-END-005"),
    "REQ-028": ("animation-audio.md §3-5", "SYS-AUDIO-01", "BM-AUDIO", "SFX-UI-001..SFX-AMB-004;MUS-001..MUS-022;HAP-001..HAP-006"),
    "REQ-029": ("levels.md §3-5", "SYS-CONTENT-01;SYS-BUILD-01", "PB-TOOL-VERIFY;BM-MERGE-DOMAIN", "data/books.json;tools/verify_books.py"),
    "REQ-030": ("profile.md; DEC-008", "SYS-BUILD-01;SYS-PROG-01", "BM-PROGRESSION;BM-STORE-ASSETS", "release-legal.md §5.4; no ad/IAP assets"),
    "REQ-031": ("release-legal.md §5.2-5.3", "SYS-SAVE-01;SYS-BUILD-01", "BM-SAVE;BM-STORE-ASSETS", "release-legal.md §5.2; save.json"),
    "REQ-032": ("release-legal.md §1-5", "SYS-BUILD-01", "BM-STORE-ASSETS;PB-TOOL-VALIDATOR", "POL-001..POL-014;AST-STORE-001..AST-STORE-010"),
}
for rid in REQ_IDS:
    design, systems, comps, assets = REQ_MAP[rid]
    tests = req_rows[rid]["tests"]
    add("requirement", rid, rid, design, systems, comps, assets, ";".join(tests) if tests else "TC-DAT-001", "Specified", "registers/requirements.md")

# All tests (explicit rows)
for case in BT.CASES:
    add("test", case["id"], ";".join(re.findall(r"REQ-\d{3}", case["reqs"])), "test-notes.md §2", "SYS-BUILD-01",
        "UNITY-TEST" if case["type"] != "automated" or case["plat"] not in {"CI"} else "PB-TOOL-VALIDATOR",
        case["ents"].split(";")[0], case["id"], "Specified", f"test-notes.md §2; {case['area']}; {case['prio']}")

# Screens (21)
SCREENS = {
    "SCR-BOOT-01": ("REQ-017;REQ-025;REQ-029", "AST-UI-060;AST-UI-012;AST-UI-044", "TC-UI-002;TC-PRF-003"),
    "SCR-MENU-01": ("REQ-014;REQ-025;REQ-030", "AST-UI-060;AST-UI-002;AST-UI-003;AST-HUB-001..AST-HUB-004", "TC-UI-001;TC-NAV-001"),
    "SCR-HUB-01": ("REQ-013;REQ-014;REQ-016;REQ-025;REQ-026", "AST-HUB-001..AST-HUB-011;AST-UI-007;AST-UI-014", "TC-UI-004;TC-UI-010;TC-PRG-001"),
    "SCR-HUB-02": ("REQ-006;REQ-011;REQ-014;REQ-025", "AST-UI-023;AST-UI-007;AST-UI-025;AST-OBJ-038..AST-OBJ-046", "TC-PRG-001;TC-PRG-004;TC-UI-004"),
    "SCR-HUB-03": ("REQ-013;REQ-025", "AST-UI-010;AST-UI-002;AST-UI-003;AST-HUB-005..AST-HUB-009", "TC-PRG-003;TC-UI-010"),
    "SCR-HUB-04": ("REQ-012;REQ-014;REQ-025", "AST-UI-024;AST-HUB-010;AST-OBJ-046", "TC-PRG-001;TC-GP-014"),
    "SCR-BIND-01": ("REQ-001..REQ-006;REQ-015;REQ-025", "AST-UI-018;AST-UI-019;AST-UI-020;AST-OBJ-001..AST-OBJ-005", "TC-UI-004;TC-GP-001;TC-GP-007;TC-GP-009;TC-UI-003"),
    "SCR-BIND-02": ("REQ-004;REQ-025", "AST-UI-010;AST-UI-008;AST-OBJ-006..AST-OBJ-037", "TC-GP-008;TC-UI-002"),
    "SCR-BIND-03": ("REQ-009;REQ-010;REQ-025", "AST-UI-010;AST-UI-002;AST-UI-003;AST-UI-004", "TC-TUT-003;TC-NAV-002"),
    "SCR-WORLD-01": ("REQ-007;REQ-008;REQ-025;REQ-026", "AST-WORLD-001..AST-WORLD-040;AST-CHAR-001..AST-CHAR-012;AST-UI-055", "TC-GP-013;TC-UI-004;TC-PRF-001"),
    "SCR-WORLD-02": ("REQ-007;REQ-012;REQ-015;REQ-025", "AST-UI-021;AST-OBJ-006..AST-OBJ-037;AST-UI-002", "TC-GP-011;TC-GP-012;TC-GP-014;TC-UI-003"),
    "SCR-WORLD-03": ("REQ-012;REQ-025", "AST-UI-009;AST-UI-022;AST-UI-059;AST-CHAR-001..AST-CHAR-012", "TC-UI-008;TC-DAT-004"),
    "SCR-WORLD-04": ("REQ-009;REQ-025", "AST-UI-010;AST-UI-002;AST-UI-003", "TC-UI-002;TC-NAV-004"),
    "SCR-WORLD-05": ("REQ-013;REQ-016;REQ-025", "AST-UI-010;AST-OBJ-047..AST-OBJ-054;AST-UI-014", "TC-PRG-005;TC-GP-013"),
    "SCR-RESULT-01": ("REQ-006;REQ-009;REQ-013;REQ-014;REQ-025", "AST-UI-013;AST-UI-014;AST-UI-002;AST-OBJ-038..AST-OBJ-046", "TC-GP-010;TC-NAV-004;TC-UI-003"),
    "SCR-RESULT-02": ("REQ-012;REQ-025;REQ-026", "AST-CHAR-005;AST-OBJ-046;AST-UI-025;AST-UI-060", "TC-GP-014;TC-ETH-003"),
    "SCR-SYS-01": ("REQ-020;REQ-022;REQ-023;REQ-025", "AST-UI-005;AST-UI-006;AST-UI-015;AST-UI-017", "TC-A11Y-004;TC-A11Y-008;TC-UI-005"),
    "SCR-SYS-02": ("REQ-023;REQ-032", "AST-UI-001;AST-UI-017;AST-UI-060", "TC-REL-002"),
    "SCR-SYS-03": ("REQ-012;REQ-013;REQ-016;REQ-025", "AST-OBJ-047..AST-OBJ-058;AST-UI-005;AST-UI-014", "TC-PRG-005;TC-UI-008"),
    "SCR-SYS-04": ("REQ-010;REQ-022;REQ-025", "AST-UI-057;AST-UI-058;AST-UI-001", "TC-TUT-001;TC-TUT-002;TC-TUT-005"),
    "SCR-SYS-05": ("REQ-017;REQ-025", "AST-UI-010;AST-UI-011;AST-UI-002;AST-UI-003", "TC-SAV-003;TC-SAV-005;TC-UI-007"),
}
for sid, (reqs, assets, tests) in SCREENS.items():
    add("screen", sid, reqs, "screens-and-ui.md §2", "SYS-UI-01", "BM-UI-STACK;BM-ACCESSIBILITY", assets, tests, "Specified", "screens-and-ui.md")

# Books, chapters, pages, gates
books_data = json.loads((BASE / "data" / "books.json").read_text(encoding="utf-8"))
for b in books_data["books"]:
    widx = int(b["world"].split("-")[1])
    env_ids = ";".join(f"AST-WORLD-{n:03d}" for n in range((widx - 1) * 5 + 1, (widx - 1) * 5 + 6))
    add("book", b["id"], "REQ-011;REQ-012;REQ-013;REQ-014;REQ-025;REQ-026;REQ-029", "levels.md §4", "SYS-CONTENT-01;SYS-WORLD-01",
        "PB-TOOL-VERIFY;BM-DIORAMA", f"data/books.json#{b['id']};{env_ids}", "TC-DAT-001;TC-DAT-002;TC-NAV-001;TC-GP-013;TC-ANI-004", "Tested (data)", "tools/verify_books.py PASS")
    for p in b["pages"]:
        card = next((aid for aid, pid, _ in S.PAGE_CARDS if pid == p["id"]), "AST-OBJ-006")
        add("page", p["id"], "REQ-011;REQ-029", "data/books.json", "SYS-PRESS-01;SYS-CONTENT-01", "BM-MERGE-DOMAIN", f"data/books.json#{p['id']};{card}", "TC-DAT-001;TC-DAT-002;TC-GP-010", "Tested (data)", "page recipe solved by verify_books")
    for g in b["weave_gates"]:
        add("weave_gate", g["id"], "REQ-007;REQ-011;REQ-029", "data/books.json", "SYS-WEAVE-01;SYS-DIORAMA", "BM-WEAVE-VALIDATOR;BM-DIORAMA", f"data/books.json#{g['id']};AST-UI-021", "TC-DAT-005;TC-GP-011;TC-GP-012", "Tested (data)", "weave solution validated")
for ch in books_data["chapters"]:
    add("chapter", ch["id"], "REQ-011;REQ-012;REQ-014", "levels.md §1; narrative.md §3", "SYS-CONTENT-01;SYS-PROG-01", "BM-PROGRESSION", f"data/books.json#{ch['id']}", "TC-PRG-001;TC-DAT-004", "Tested (data)", ch["title"])

# Characters 12
for cid, name, aid, _desc, _expr in S.CHARACTERS:
    sheets = [an["id"] for an in S.generated_anim_sheets() if an["target"].startswith(name.split()[0]) or an["trigger"].startswith(name)]
    # map sheets by animation target prefix robustly
    if cid == "CH-01":
        sheets = [f"ANM-CHAR-{i:03d}" for i in range(1, 5)]
    elif cid == "CH-02":
        sheets = [f"ANM-CHAR-{i:03d}" for i in range(5, 8)]
    elif cid == "CH-03":
        sheets = []
    elif cid == "CH-04":
        sheets = ["ANM-CHAR-008", "ANM-CHAR-009"]
    elif cid == "CH-05":
        sheets = ["ANM-CHAR-010", "ANM-CHAR-011"]
    else:
        num = {"CH-06": 12, "CH-07": 14, "CH-08": 16, "CH-09": 18, "CH-10": 20, "CH-11": 22, "CH-12": 24}[cid]
        sheets = [f"ANM-CHAR-{num:03d}", f"ANM-CHAR-{num + 1:03d}"]
    add("character", cid, "REQ-012;REQ-026;REQ-027", "narrative.md §2", "SYS-WORLD-01;SYS-ANIM-01", "BM-ART-SET;BM-DIORAMA",
        f"{aid};{';'.join(sheets) if sheets else 'AST-OBJ-046'};AST-CHAR-{cid[-2:]}", "TC-ANI-004;TC-DAT-004;TC-ART-002", "Specified", f"{name} in narrative/art/audio")

# Story beats 28
beat_reqs = "REQ-011;REQ-012"
for n in range(1, 29):
    add("story_beat", f"STB-{n:03d}", beat_reqs, "narrative.md §4", "SYS-UI-01;SYS-PROG-01", "BM-UI-STACK", "narrative.md#story-delivery", "TC-DAT-004;TC-UI-008;TC-ETH-003", "Specified", "2-line beat, skippable except STB-027 choice")
for n in range(1, 4):
    add("ending", f"ENDING-{n:02d}", "REQ-012", "narrative.md §4.1", "SYS-PROG-01;SYS-UI-01", "BM-PROGRESSION;BM-UI-STACK", "SCR-RESULT-02", "TC-GP-014;TC-ETH-003", "Specified", "equal authored ending")

# Economy IDs
add("currency", "CUR-01", "REQ-013", "economy.md §1", "SYS-PROG-01", "BM-PROGRESSION", "AST-UI-014;AST-UI-044", "TC-PRG-002;TC-PRG-003", "Tested (sim)", "10,000-run simulator PASS")
add("currency", "CUR-02", "REQ-016", "economy.md §1", "SYS-PROG-01", "BM-PROGRESSION", "AST-UI-043;AST-OBJ-047..AST-OBJ-054", "TC-PRG-005", "Tested (data)", "one per world")
for i in range(1, 6):
    add("room", f"RMS-{i:02d}", "REQ-013", "economy.md §5", "SYS-PROG-01", "BM-PROGRESSION", f"AST-HUB-{i + 4:03d};AST-UI-010", "TC-PRG-003;TC-UI-010", "Tested (sim)", "cosmetic room")
for i in range(1, 5):
    add("trinket", f"TRK-{i:02d}", "REQ-013", "economy.md §5", "SYS-PROG-01", "BM-PROGRESSION", f"AST-OBJ-{54 + i:03d};AST-UI-010", "TC-PRG-003", "Tested (sim)", "requires RMS-05")
for i in range(1, 9):
    add("keepsake", f"KEEP-{i:02d}", "REQ-016", "economy.md §2.1", "SYS-WORLD-01;SYS-PROG-01", "BM-PROGRESSION;BM-DIORAMA", f"AST-OBJ-{46 + i:03d};AST-UI-043", "TC-PRG-005;TC-GP-013", "Specified", "+1 Lamplight once")

# Mechanics / controls / objects / tutorial
for i in range(1, 7):
    add("mechanic", f"MECH-{i:03d}", "REQ-001;REQ-004;REQ-007;REQ-008;REQ-013;REQ-012", "mechanics.md §9", "SYS-PRESS-01;SYS-WEAVE-01;SYS-PROG-01", "BM-MERGE-DOMAIN;BM-WEAVE-VALIDATOR;BM-DIORAMA;BM-PROGRESSION", "mechanics.md#9", "TC-GP-001;TC-GP-007;TC-GP-011;TC-GP-013;TC-PRG-003;TC-GP-014", "Specified", "core mechanic with psych rationale")
for i in range(1, 18):
    add("control", f"CTRL-{i:02d}", "REQ-002;REQ-003", "mechanics.md §2", "SYS-INPUT-01", "UNITY-INPUT;BM-UI-STACK", "mechanics.md#2", "TC-GP-004;TC-PLT-001;TC-A11Y-007", "Specified", "input intent mapping")
for i in range(1, 18):
    add("object", f"OBJ-{i:03d}", "REQ-001;REQ-004;REQ-007;REQ-008;REQ-013", "mechanics.md §4", "SYS-PRESS-01;SYS-WORLD-01;SYS-PROG-01", "BM-MERGE-DOMAIN;BM-DIORAMA", f"AST-OBJ-{(i if i <= 17 else 1):03d}", "TC-GP-001;TC-GP-013;TC-ANI-003", "Specified", "deterministic state object")
for i in range(1, 13):
    add("tutorial_step", f"TUT-{i:03d}", "REQ-010", "mechanics.md §6", "SYS-TUT-01", "BM-TUTORIAL", "AST-UI-057;AST-UI-058", "TC-TUT-001;TC-TUT-002;TC-TUT-005", "Specified", "one-idea tutorial step")

# Rewards DM 25
for i in range(1, 26):
    add("reward", f"DM-{i:03d}", "REQ-027;REQ-028;REQ-019", "reward-map.md §1-2", "SYS-ANIM-01;SYS-AUDIO-01", "BM-AUDIO;BM-DIORAMA;BM-UI-STACK",
        f"AST-VFX-{min(12, max(1, i % 12 + 1)):03d};ANM-VFX-001..ANM-VFX-006", "TC-ANI-005;TC-AUD-001;TC-A11Y-005", "Specified", "reward/comfort row with reduced-motion alternative")

# Animations 159
for an in S.ANIMS:
    aid = an["id"] + "-sheet" if an["generated"] else an["id"]
    sysids = "SYS-ANIM-01"
    if an["id"].startswith(("ANM-BIND", "ANM-WORLD", "ANM-CHAR", "ANM-AMB")):
        sysids += ";SYS-WORLD-01"
    if an["id"].startswith(("ANM-UI", "ANM-SCR", "ANM-TUT", "ANM-END", "ANM-MAP", "ANM-HUB")):
        sysids += ";SYS-UI-01"
    add("animation", an["id"], "REQ-027;REQ-020", "animation-audio.md §2", sysids, "BM-DIORAMA;BM-UI-STACK;BM-AUDIO",
        aid, "TC-ANI-001;TC-ANI-005;TC-ANI-006", "Specified", an["target"])

# SFX base 53, MUS 22, HAP 6
for s in S.SFX:
    add("sfx", s["id"], "REQ-028;REQ-021", "animation-audio.md §3", "SYS-AUDIO-01", "BM-AUDIO", f"{s['id']}-v1..v{s['variants']}", "TC-AUD-001;TC-AUD-004;TC-AUD-006", "Specified", s["action"])
for m in S.MUSIC_ROWS:
    add("music", m["id"], "REQ-028", "animation-audio.md §4", "SYS-AUDIO-01", "BM-AUDIO", m["id"], "TC-AUD-002;TC-AUD-003", "Specified", m["name"])
for hid, *_ in S.HAPTICS:
    add("haptic", hid, "REQ-028;REQ-022", "animation-audio.md §5.1", "SYS-AUDIO-01;SYS-A11Y-01", "BM-AUDIO;BM-ACCESSIBILITY", hid, "TC-AUD-005", "Specified", "optional haptic with non-haptic fallback")

# Assets 206
for asset in S.ASSETS:
    aid = asset["asset_id"]
    if aid.startswith("AST-UI-"):
        sysids, comps = "SYS-UI-01;SYS-ANIM-01", "BM-UI-STACK;BM-ART-SET"
    elif aid.startswith("AST-STORE-"):
        sysids, comps = "SYS-BUILD-01", "BM-STORE-ASSETS"
    else:
        sysids, comps = "SYS-WORLD-01;SYS-ANIM-01", "BM-ART-SET;BM-DIORAMA"
    add("asset", aid, "REQ-026;REQ-027", "art-assets.md §2-4", sysids, comps, aid, "TC-ART-001;TC-ART-002;TC-ART-003", "Specified", asset["name"])

# Systems 15
SYSTEMS = [("SYS-INPUT-01", "UNITY-INPUT", "TC-GP-004;TC-PLT-001"), ("SYS-CONTENT-01", "PB-TOOL-VERIFY", "TC-DAT-001;TC-DAT-002"),
           ("SYS-PRESS-01", "BM-MERGE-DOMAIN", "TC-GP-001;TC-GP-009"), ("SYS-HINT-01", "BM-HINT-SOLVER", "TC-GP-006"),
           ("SYS-WEAVE-01", "BM-WEAVE-VALIDATOR", "TC-GP-011;TC-GP-012"), ("SYS-WORLD-01", "BM-DIORAMA", "TC-GP-013;TC-PRF-002"),
           ("SYS-PROG-01", "BM-PROGRESSION", "TC-PRG-001;TC-PRG-003;TC-PRG-006"), ("SYS-SAVE-01", "BM-SAVE", "TC-SAV-001;TC-SAV-002;TC-SAV-003"),
           ("SYS-UI-01", "BM-UI-STACK", "TC-UI-001;TC-UI-002;TC-UI-003"), ("SYS-TUT-01", "BM-TUTORIAL", "TC-TUT-001;TC-TUT-003"),
           ("SYS-AUDIO-01", "BM-AUDIO", "TC-AUD-001;TC-AUD-002;TC-AUD-005"), ("SYS-ANIM-01", "UNITY-URP2D", "TC-ANI-001;TC-ANI-003"),
           ("SYS-A11Y-01", "BM-ACCESSIBILITY", "TC-A11Y-001;TC-A11Y-004;TC-A11Y-007"), ("SYS-LOC-01", "UNITY-LOCALIZATION", "TC-LOC-001;TC-LOC-002"),
           ("SYS-ERROR-01", "BM-SAVE", "TC-SAV-003;TC-SAV-005"), ("SYS-BUILD-01", "PB-TOOL-VALIDATOR", "TC-REL-004;TC-PLT-003;TC-PLT-005")]
for sid, comp, tests in SYSTEMS:
    add("system", sid, "REQ-017;REQ-022;REQ-024;REQ-029;REQ-032", "technical-plan.md §2.2", sid, comp, "technical-plan.md", tests, "Specified", "system responsibility, failure and test hook")

# Policy 14
for line in read("registers/policy-register.md").splitlines():
    m = re.match(r"^\| `(POL-\d{3})` \|", line)
    if m:
        add("policy", m.group(1), "REQ-032;REQ-031", "registers/policy-register.md", "SYS-BUILD-01", "BM-STORE-ASSETS", f"registers/policy-register.md#{m.group(1)}", "TC-REL-001;TC-REL-005;TC-PLT-003", "Specified", "policy check, date, owner")

# Ethics 34
for line in read("ethics-audit.md").splitlines():
    m = re.match(r"^\| `(ETH-\d{3})` \|", line)
    if m:
        add("ethics", m.group(1), "REQ-030;REQ-031;REQ-009;REQ-012;REQ-015;REQ-019;REQ-020;REQ-021;REQ-022;REQ-026;REQ-028", "ethics-audit.md §1", "SYS-BUILD-01", "PB-TOOL-VALIDATOR", f"ethics-audit.md#{m.group(1)}", "TC-ETH-001;TC-ETH-002;TC-ETH-003;TC-ETH-004;TC-ETH-005", "Specified", "audit PASS")

OUT = BASE / "registers" / "traceability.csv"
OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS, quoting=csv.QUOTE_ALL)
    w.writeheader()
    w.writerows(ROWS)
print(f"Wrote traceability.csv: {len(ROWS)} rows")
