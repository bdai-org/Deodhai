#!/usr/bin/env python3
"""
Automated CI verification for the Deodhai BDAI repository (v1.0.0).
Checks:
  1. All 14 TTF and 14 WOFF2 fonts exist, load cleanly, and are stamped Version 1.0.0.
  2. Full 104-codepoint Devanagari coverage (U+0900-U+097F), 0 Bengali codepoints.
  3. Required OpenType dev2/deva GSUB & GPOS features present on all 14 styles.
  4. PowerShell scripts are strictly ASCII-safe (Windows PowerShell 5.1 & 7+).
  5. JSON config/mapping files and Keyman XML files parse cleanly.
  6. Web specimen & INSCRIPT tester relative font references resolve.
"""

import json
import os
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent

EXPECTED_STYLES = [
    "DeodhaiBDAI-Thin",
    "DeodhaiBDAI-Light",
    "DeodhaiBDAI-Regular",
    "DeodhaiBDAI-Italic",
    "DeodhaiBDAI-Medium",
    "DeodhaiBDAI-SemiBold",
    "DeodhaiBDAI-Bold",
    "DeodhaiBDAI-BoldItalic",
    "DeodhaiBDAI-ExtraBold",
    "DeodhaiBDAI-Black",
    "DeodhaiBDAI-Condensed",
    "DeodhaiBDAI-Expanded",
    "DeodhaiBDAI-Mono",
    "DeodhaiBDAI-DisplayOutline",
]

REQUIRED_GSUB = {"akhn", "blwf", "half", "nukt", "pres", "rphf", "vatu"}
REQUIRED_GPOS = {"abvm", "blwm", "mark", "mkmk"}
REQUIRED_SCRIPTS = {"DFLT", "dev2", "deva"}

# Key Devanagari codepoints including v1.0.0 polish & Hind parity symbols
SPOT_CODEPOINTS = [
    0x0901, 0x0902, 0x0903, 0x0905, 0x0906, 0x0907, 0x0908, 0x0909, 0x090A,
    0x090B, 0x090C, 0x090D, 0x090F, 0x0910, 0x0911, 0x0913, 0x0914, 0x0915,
    0x092C, 0x092E, 0x0930, 0x0935, 0x0938, 0x093E, 0x093F, 0x0940, 0x0941,
    0x0942, 0x0943, 0x0945, 0x0947, 0x0948, 0x0949, 0x094B, 0x094C, 0x094D,
    0x0950, 0x0962, 0x0963, 0x0964, 0x0965, 0x0970,
]


def verify_fonts() -> None:
    ttf_dir = ROOT / "fonts" / "ttf"
    woff2_dir = ROOT / "fonts" / "woff2"

    for stem in EXPECTED_STYLES:
        ttf_path = ttf_dir / f"{stem}.ttf"
        woff2_path = woff2_dir / f"{stem}.woff2"
        assert ttf_path.is_file(), f"Missing TTF: {ttf_path}"
        assert woff2_path.is_file(), f"Missing WOFF2: {woff2_path}"

        tt = TTFont(ttf_path)
        ver = tt["name"].getDebugName(5)
        assert ver == "Version 1.0.0", f"{stem}: expected 'Version 1.0.0', got {ver!r}"
        assert abs(tt["head"].fontRevision - 1.0) < 0.005, f"{stem}: bad fontRevision"

        cmap = tt.getBestCmap()
        deva_cps = {cp for cp in cmap if 0x0900 <= cp <= 0x097F}
        beng_cps = {cp for cp in cmap if 0x0980 <= cp <= 0x09FF}
        assert len(deva_cps) == 104, f"{stem}: expected 104 Devanagari cps, got {len(deva_cps)}"
        assert len(beng_cps) == 0, f"{stem}: unexpected Bengali cps: {sorted(beng_cps)}"
        for cp in SPOT_CODEPOINTS:
            assert cp in cmap, f"{stem}: missing U+{cp:04X}"

        gsub_scripts = {s.ScriptTag for s in tt["GSUB"].table.ScriptList.ScriptRecord}
        gsub_feats = {f.FeatureTag for f in tt["GSUB"].table.FeatureList.FeatureRecord}
        gpos_feats = {f.FeatureTag for f in tt["GPOS"].table.FeatureList.FeatureRecord}
        assert REQUIRED_SCRIPTS.issubset(gsub_scripts), f"{stem}: missing GSUB scripts"
        assert REQUIRED_GSUB.issubset(gsub_feats), f"{stem}: missing GSUB features"
        assert REQUIRED_GPOS.issubset(gpos_feats), f"{stem}: missing GPOS features"
        tt.close()

        wf = TTFont(woff2_path)
        assert wf.flavor == "woff2", f"{stem}.woff2: unexpected flavor {wf.flavor!r}"
        wf.close()

    print(f"[PASS] Fonts: all {len(EXPECTED_STYLES)} TTF + WOFF2 styles verified (Version 1.0.0, 104 Deva cps, dev2/deva).")


def verify_powershell_ascii() -> None:
    ps_files = sorted(ROOT.rglob("*.ps1"))
    assert ps_files, "No .ps1 files found!"
    for ps in ps_files:
        raw = ps.read_bytes()
        bad = [b for b in raw if b > 127]
        assert not bad, f"Non-ASCII byte(s) in {ps.relative_to(ROOT)}: {bad[:5]}"
    print(f"[PASS] PowerShell ASCII check: {len(ps_files)} script(s) strictly ASCII-safe.")


def verify_json_and_xml() -> None:
    json_files = [
        ROOT / "fonts" / "codepoint_mapping.json",
        ROOT / "configs" / "vscode_settings_snippet.json",
    ]
    for jf in json_files:
        assert jf.is_file(), f"Missing JSON: {jf}"
        json.loads(jf.read_text(encoding="utf-8"))

    xml_files = sorted(list(ROOT.rglob("*.kpj")) + list(ROOT.rglob("*.kps")) + list(ROOT.rglob("*.kvks")))
    assert len(xml_files) == 6, f"Expected 6 Keyman XML files, found {len(xml_files)}"
    for xf in xml_files:
        ET.parse(xf)

    print(f"[PASS] Structured files: {len(json_files)} JSON + {len(xml_files)} Keyman XML files valid.")


def verify_web_and_docs() -> None:
    for html_name in ("deodhai.html", "specimen.html", "inscript-tester.html"):
        hp = ROOT / "web" / html_name
        assert hp.is_file(), f"Missing web file: {hp}"
        txt = hp.read_text(encoding="utf-8")
        assert "../fonts/woff2/DeodhaiBDAI-Regular.woff2" in txt, f"{html_name}: broken relative font path"

    required_docs = [
        ROOT / "docs" / "Deodhai_BDAI_Master_Copy_Devanagari_v1.0.0_2027.pdf",
        ROOT / "docs" / "Deodhai_BDAI_Writing_Practice_Workbook_Devanagari_v1.0.0_2027.pdf",
        ROOT / "docs" / "images" / "Deodhai_BDAI_Devanagari_v1.0.0_Proof_Sheet.png",
        ROOT / "docs" / "images" / "social-preview.png",
    ]
    for dp in required_docs:
        assert dp.is_file() and dp.stat().st_size > 1024, f"Missing or empty doc asset: {dp}"

    assert (ROOT / "robots.txt").is_file(), "Missing robots.txt"
    ET.parse(ROOT / "sitemap.xml")
    print(f"[PASS] Web docs (deodhai.html/specimen/tester), robots.txt, sitemap.xml & {len(required_docs)} archival assets verified.")


def main() -> int:
    verify_fonts()
    verify_powershell_ascii()
    verify_json_and_xml()
    verify_web_and_docs()
    print("ALL DEODHAI BDAI REPOSITORY CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
