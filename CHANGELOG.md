# Changelog

All notable changes to the **Deodhai BDAI** font suite and typing ecosystem are documented in this file.

## [1.0.0] — 2027-01-01 (Official 2027 Production Release)

### Highlights
* **100% Devanagari Unicode Standard (`U+0900–U+097F`, `brx-Deva`):** Full drop-in compatibility with existing Bodo Devanagari documents, dictionaries, NLP datasets (`brx_Deva`), and Windows built-in Hindi Traditional / Bodo INSCRIPT keyboards (104 Devanagari codepoints, 100% parity with Hind, zero Bengali codepoints).
* **14 Optically Harmonized Print Styles (`.ttf` & `.woff2`):** `Thin`, `Light`, `Regular`, `Italic`, `Medium`, `SemiBold`, `Bold`, `Bold Italic`, `ExtraBold`, `Black`, `Condensed`, `Expanded`, `Mono` (`1280u`), and `Display Outline`.
* **Modern Digital Print Typography:** Uniform stroke weights, continuous level Shirorekha (`y = 1274`), unified baseline (`y = 0`), reordered short/long vowel pairs (`1–18`), de-duplicated consonants (`ग/घ`, `ड/ढ`, `ओ/झ`, `ठ/ष`), distinct standalone `ऍ`/`ऑ`, auxiliary symbols (`ॐ`, `॰`, `ॢ`, `ॣ`), harmonized international `1234567890` numerals, and native Deodhai dandas (`।`/`॥`).
* **Full Indic OpenType Engine (`dev2` & `deva`):**
  * `GSUB`: `nukt`, `akhn` (`क्ष`, `ज्ञ`), `rphf` (`सोर्गो`, `स्वर्ग`), `blwf`/`vatu` (`क्रा`, `फ्रा`, `क्रु`), 32 universal `half`-forms (`ब्याव`, `स्त`, `न्द`, `म्प`, `ङ्क`), and `pres` wide-conjunct `ि` centering (`स्ति`, `न्दि`, `म्पि`, `ब्यावि`).
  * `GPOS`: `abvm`, `blwm`, `mark`, and `mkmk` mark-to-mark stacking.
* **Complete Windows Typing Ecosystem:**
  * Zero-dependency Python `Typing_IME.pyw` supporting both Standard Devanagari **INSCRIPT** (default) and **Roman Phonetic** modes.
  * AutoHotkey v2.0 INSCRIPT script, Keyman Developer 17/18 (`brx-Deva`) INSCRIPT & Phonetic projects, and zero-install browser testers.
* **Archival & Classroom PDFs:** Official 6-page A4 Master Copy PDF and 12-page printable A4 Writing Practice Workbook PDF.
