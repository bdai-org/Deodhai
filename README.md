# Ancient Bodo Deodhai Script — `Deodhai BDAI` (v1.0.0)

[![CI](https://github.com/bdai-org/Deodhai/actions/workflows/ci.yml/badge.svg)](https://github.com/bdai-org/Deodhai/actions/workflows/ci.yml)
[![Release](https://img.shields.io/badge/release-v1.0.0-7a2e1d?style=flat-square)](https://github.com/bdai-org/Deodhai/releases/tag/v1.0.0)
[![Unicode](https://img.shields.io/badge/Unicode-Devanagari%20U%2B0900--U%2B097F-28587b?style=flat-square)](#unicode--opentype-specification)
[![Styles](https://img.shields.io/badge/Font%20Styles-14%20(TTF%20%2B%20WOFF2)-3b6e4c?style=flat-square)](#the-14-style-font-family)
[![Font License](https://img.shields.io/badge/Font%20License-SIL%20OFL%201.1-blue?style=flat-square)](LICENSE)
[![Code License](https://img.shields.io/badge/Tools%20License-MIT-green?style=flat-square)](LICENSE-CODE)

Official digital font family, Indic OpenType (`dev2`/`deva`) shaping engine, Windows typing ecosystem, and archival learning materials for the **Ancient Bodo Deodhai Script**, developed and maintained by the **Bodo Digital Archive Initiative ([BDAI Organization](https://github.com/bdai-org))**.

Reconstructed and engineered by **Anjay Daimary** from the historical Deodhai script documentation collected by **Kalaguru Bishnu Prasad Rabha**.

**Full History & Official Web Documentation:** [`https://bdai-org.github.io/Deodhai/web/deodhai.html`](https://bdai-org.github.io/Deodhai/web/deodhai.html)

---

## Visual Proof Sheet (`v1.0.0` — 100% Devanagari Standard)

![Deodhai BDAI v1.0.0 Proof Sheet](docs/images/Deodhai_BDAI_Devanagari_v1.0.0_Proof_Sheet.png)

> **100% Drop-In Devanagari Compatibility:** `Deodhai BDAI v1.0.0` maps all 104 Devanagari codepoints (`U+0900–U+097F`, BCP-47 `brx-Deva`) with 100% parity against Hind, Mangal, and Noto Sans Devanagari. Any existing Bodo Devanagari document, dictionary, textbook, or `brx_Deva` corpus renders immediately in Ancient Bodo Deodhai simply by selecting the **`Deodhai BDAI`** font—preserving full searchability, copy-paste fidelity, and native Windows keyboard support.

---

## Quick Start (Windows 10 & Windows 11)

1. Download **`Deodhai_BDAI_Official_2027_Distribution_v1.0.0.zip`** from the [v1.0.0 Release Page](https://github.com/bdai-org/Deodhai/releases/tag/v1.0.0) (or clone this repository).
2. Close **MS Word**, **WordPad**, **Notepad++**, and **VS Code**.
3. Run the per-user installer (no Administrator privileges required):
   ```powershell
   # Optional: remove earlier proofing versions cleanly first
   powershell -ExecutionPolicy Bypass -File .\scripts\uninstall_deodhai_fonts.ps1

   # Install all 14 v1.0.0 TrueType styles
   powershell -ExecutionPolicy Bypass -File .\scripts\install_windows_fonts.ps1
   ```
   *(Or simply double-click `scripts\02_Install_Deodhai_v1.0.0_Fonts.bat`.)*
4. Reopen your application, choose **`Deodhai BDAI`** (or **`Deodhai BDAI Mono`** for code/data editors), and start typing using either:
   * Windows' built-in **Hindi Traditional / Bodo INSCRIPT** keyboard (`Win + Space`), **or**
   * The bundled zero-dependency **`typing/python_ime/Typing_IME.pyw`** (supports both Standard Devanagari **INSCRIPT** and **Roman Phonetic** globally across MS Word, WordPad, Notepad, Notepad++, VS Code, and web browsers).

---

## The 14-Style Font Family

All 14 styles are shipped in both **Desktop TrueType (`fonts/ttf/`)** and **Web Open Font Format 2 (`fonts/woff2/`)** stamped **`Version 1.0.0`**.

| # | Style | File Stem | Weight | Width / Variant | Best Use Case |
| :-: | :--- | :--- | :-: | :--- | :--- |
| 01 | **Thin** | `DeodhaiBDAI-Thin` | 100 | Normal | Fine editorial headings, minimalist covers |
| 02 | **Light** | `DeodhaiBDAI-Light` | 300 | Normal | Subheadings, captions, archival footnotes |
| 03 | **Regular** | `DeodhaiBDAI-Regular` | 400 | Normal | Books, textbooks, MS Word, WordPad, web body |
| 04 | **Italic** | `DeodhaiBDAI-Italic` | 400 | Italic (11°) | Emphasis, linguistic citations, glosses |
| 05 | **Medium** | `DeodhaiBDAI-Medium` | 500 | Normal | UI labels, dictionaries, clean screen reading |
| 06 | **SemiBold** | `DeodhaiBDAI-SemiBold` | 600 | Normal | Section headers, dictionary headwords |
| 07 | **Bold** | `DeodhaiBDAI-Bold` | 700 | Normal | Chapter titles, signage, emphasis |
| 08 | **Bold Italic** | `DeodhaiBDAI-BoldItalic` | 700 | Italic (11°) | Featured quotes, strong editorial callouts |
| 09 | **ExtraBold** | `DeodhaiBDAI-ExtraBold` | 800 | Normal | Posters, banners, cultural publications |
| 10 | **Black** | `DeodhaiBDAI-Black` | 900 | Normal | Mastheads, book covers, exhibition titles |
| 11 | **Condensed** | `DeodhaiBDAI-Condensed` | 400 | Condensed (80%) | Multi-column dictionaries, dense tables |
| 12 | **Expanded** | `DeodhaiBDAI-Expanded` | 400 | Expanded (118%) | Wide display titles, certificates |
| 13 | **Mono** | `DeodhaiBDAI-Mono` | 400 | Monospace (1280u) | VS Code, Notepad++, JSON/CSV/TSV NLP datasets |
| 14 | **Display Outline** | `DeodhaiBDAI-DisplayOutline` | 400 | Hollow Outline | Tracing worksheets, book covers, branding |

---

## Unicode & OpenType Specification

* **Grid & Metrics (`UPM = 2048`):**
  * **Unified Print Baseline:** `y = 0` across all full vowels, consonants, stems, dandas, and numerals.
  * **Continuous Level Shirorekha:** `y = 1274` (matched to Noto Sans Devanagari & Hind).
  * **Inner Hanging Belly & Half-Forms:** `y = 220–1274` (~78–80% body proportion).
  * **Top Mātrā & Reph Band:** `y = 1335–1725` | **Bottom Mātrā & Phala Band:** `y = -415 to -65`.
  * **Line Box:** `Ascent = 1880`, `Descent = -760`, `WinAscent = 1900`, `WinDescent = 780`, `Space = 620u`.
* **Unicode Coverage (`fonts/codepoint_mapping.json`):**
  * **104 Devanagari Codepoints (`U+0900–U+097F`):** 100% character parity with `HIND-REGULAR.TTF`, including reordered short/long vowel pairs, distinct standalone candra vowels (`ऍ U+090D`, `ऑ U+0911`), Bodo `w-kār` (`/ɯ/` at `ॅ U+0945`, `ॕ U+0955`, and `U+E04D`), `ॉ U+0949`, `ॐ U+0950`, `॰ U+0970`, vocalic `ॢ`/`ॣ` (`U+0962`/`U+0963`), and native Deodhai dandas (`।`/`॥`).
  * **Harmonized Numerals & Punctuation:** International `1234567890` mapped to both ASCII `0–9` and Devanagari `०–९` (`U+0966–U+096F`), Bodo glottal tone apostrophe (`'` / `ʼ U+02BC` for `बर'`), full ASCII punctuation, and IAST transliteration diacritics.
* **OpenType Indic Shaping (`dev2` & `deva`):**
  * **GSUB:** `nukt` (`ड़`, `ढ़`, `य़`), `akhn` (`क्ष`, `ज्ञ`), `rphf` (Reph: `सोर्गो`, `स्वर्ग`), `blwf`/`vatu` (Ra-phala: `क्रा`, `फ्रा`, `क्रु`), 32 universal `half`-forms (`ब्याव`, `स्त`, `न्द`, `म्प`, `ङ्क`), and `pres` (contextual `m02_i.wide` centering over wide clusters: `स्ति`, `न्दि`, `म्पि`, `ब्यावि`).
  * **GPOS:** `abvm`, `blwm`, `mark`, and `mkmk` (e.g., `क्रु` and `में` stacking).

---

## Typing Support (`typing/`)

### 1. Zero-Dependency Windows System-Wide IME (`typing/python_ime/Typing_IME.pyw`)
Works in **MS Word, WordPad, Notepad, Notepad++, VS Code, browsers, Excel, and any Windows input field** using pure Python 3 standard library (`Win32 WH_KEYBOARD_LL` + atomic UTF-16 `SendInput` + non-activating floating toolbar):

* **`Ctrl + Alt + D`** or **`F8`** — Toggle **DEODHAI: ON** / **ENGLISH**
* **`Ctrl + Alt + L`** — Switch layout between **Standard Devanagari INSCRIPT** (default) and **Roman Phonetic**
* **`Ctrl + Alt + K`** — Open / close the clickable visual keypad (never steals focus)
* **`Ctrl + Alt + '`** — Insert literal Bodo high-tone apostrophe `'` (`बर'`)
* **`Ctrl + Alt + Q`** — Quit cleanly

Optional Desktop + Windows Startup shortcut:
```powershell
powershell -ExecutionPolicy Bypass -File .\typing\python_ime\Create_IME_Shortcut.ps1 -AddToStartup
```

### 2. Standard Devanagari INSCRIPT Quick Reference
Matches Windows **Hindi Traditional / Bodo INSCRIPT** key-for-key:

| Keys (INSCRIPT) | Output | Example |
| :--- | :--- | :--- |
| `a` / `A` · `b` · `e` / `E` · `d` / `D` | `ो` / `ओ` · `व` · `ा` / `आ` · `्` / `अ` | `capex` → **`मोजां`** |
| `f` / `F` · `r` / `R` · `g` / `G` · `t` / `T` | `ि` / `इ` · `ी` / `ई` · `ु` / `उ` · `ू` / `ऊ` | `Kgngcye/` → **`खुलुमबाय`** |
| `s` / `S` · `w` / `W` · `q` / `Q` | `े` / `ए` · `ै` / `ऐ` · `ौ` / `औ` | `osAOeF` → **`देओधाइ`** |
| `Shift+2 (@)` · `x` / `X` · `>` / `>>` | `ॅ` (Bodo `w-kār`) · `ं` / `ँ` · `।` / `॥` | `yd/eb` → **`ब्याव`**, `kdje` → **`क्रा`**, `majdia` → **`सोर्गो`** |
| `Shift+3`..`Shift+8` | `्र` · `र्` · `ज्ञ` · `त्र` · `क्ष` · `श्र` | `mdlf` → **`स्ति`**, `mdbjdi` → **`स्वर्ग`** |

### 3. Additional Included Typing Engines
* **AutoHotkey v2.0:** `typing/autohotkey_v2/Deodhai_BDAI_INSCRIPT_v1.1.ahk`
* **Keyman Developer 17/18 (`brx-Deva`):** `typing/keyman_inscript/bdai_deodhai_inscript.kpj` and `typing/keyman_phonetic/bdai_deodhai_deva.kpj`
* **Offline Browser Testers:** Open `web/specimen.html` (all 14 styles) or `web/inscript-tester.html` (live INSCRIPT sandbox) directly in any browser.

---

## Editor Setup (VS Code & Notepad++)

* **VS Code:** Merge `configs/vscode_settings_snippet.json` into your User or Workspace `settings.json` (`editor.fontFamily: "'Deodhai BDAI Mono', 'Consolas', monospace"`, `editor.lineHeight: 1.65`, `editor.fontLigatures: true`, `files.encoding: "utf8"`).
* **Notepad++:** Enable **Settings → Preferences → MISC. → Rendering mode → DirectWrite** (restart Notepad++), then select **`Deodhai BDAI`** or **`Deodhai BDAI Mono`** in **Settings → Style Configurator → Global Styles** and lock **New Document** encoding to **UTF-8**.

---

## Official Archival & Classroom Documents (`docs/`)

* **[Archival Master Copy PDF (6 Pages, A4)](docs/Deodhai_BDAI_Master_Copy_Devanagari_v1.0.0_2027.pdf):** Complete v1.0.0 specification, reordered vowels (1–18), Five Vargas (1–25), modifiers, 15 Devanagari mātrās, conjunct matrix, and 14-style specimen.
* **[Writing Practice Workbook PDF (12 Pages, A4)](docs/Deodhai_BDAI_Writing_Practice_Workbook_Devanagari_v1.0.0_2027.pdf):** Printable classroom tracing workbook featuring Model, Trace (solid + hollow outline), and blank 4-line guides for all letters, mātrās, conjuncts, numerals (`0–9`), and Bodo sentences.

---

## Repository Structure

```text
Deodhai/
├── .github/
│   └── workflows/
│       └── ci.yml                # Automated CI: IME tests, 14-font & XML/PS1 checks
├── README.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE                       # SIL Open Font License 1.1 (Fonts)
├── LICENSE-CODE                  # MIT License (Scripts, IME & Tools)
├── RELEASE_NOTES_v1.0.0.md
├── configs/
│   └── vscode_settings_snippet.json
├── docs/
│   ├── Deodhai_BDAI_Master_Copy_Devanagari_v1.0.0_2027.pdf
│   ├── Deodhai_BDAI_Writing_Practice_Workbook_Devanagari_v1.0.0_2027.pdf
│   └── images/
│       └── Deodhai_BDAI_Devanagari_v1.0.0_Proof_Sheet.png
├── fonts/
│   ├── codepoint_mapping.json
│   ├── ttf/                      # 14 compiled v1.0.0 TrueType fonts
│   └── woff2/                    # 14 compiled v1.0.0 Web fonts
├── scripts/
│   ├── 01_Uninstall_Previous_Deodhai_Fonts.bat
│   ├── 02_Install_Deodhai_v1.0.0_Fonts.bat
│   ├── 03_Start_Deodhai_Typing_IME.bat
│   ├── install_windows_fonts.ps1
│   └── uninstall_deodhai_fonts.ps1
├── typing/
│   ├── README_INSCRIPT.txt
│   ├── autohotkey_v2/
│   ├── keyman_inscript/
│   ├── keyman_phonetic/
│   └── python_ime/
├── robots.txt
├── sitemap.xml
└── web/
    ├── deodhai.html              # Full history (Ancient to 2027) & SEO/JSON-LD documentation
    ├── inscript-tester.html
    └── specimen.html
```

---

## Web Usage (`@font-face`)

```css
@font-face {
  font-family: 'Deodhai BDAI';
  src: url('fonts/woff2/DeodhaiBDAI-Regular.woff2') format('woff2'),
       url('fonts/ttf/DeodhaiBDAI-Regular.ttf') format('truetype');
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}

.deodhai-text {
  font-family: 'Deodhai BDAI', 'Noto Sans Devanagari', sans-serif;
  line-height: 1.7;
}
```

---

## Licensing & Attribution

* **Fonts (`fonts/ttf/`, `fonts/woff2/`):** Licensed under the **SIL Open Font License, Version 1.1** ([LICENSE](LICENSE)). The auxiliary `ॐ` (`U+0950`) symbol incorporates open-source outlines harmonized from the Hind typeface family (Indian Type Foundry, SIL OFL 1.1).
* **Software, IME, Keyboards & Scripts (`scripts/`, `typing/`, `web/`):** Licensed under the **MIT License** ([LICENSE-CODE](LICENSE-CODE)).
* **Citation:**
  > Bodo Digital Archive Initiative (BDAI Organization). (2027). *Deodhai BDAI: Ancient Bodo Deodhai Script Digital Font Suite & Typing Ecosystem (Version 1.0.0)*. Engineered by Anjay Daimary. https://github.com/bdai-org/Deodhai
