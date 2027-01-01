# Contributing to Deodhai BDAI

Thank you for helping preserve and advance the **Ancient Bodo Deodhai Script** with the **Bodo Digital Archive Initiative (BDAI Organization)**.

## How You Can Contribute

1. **Glyph & Linguistic Feedback:** Open an issue with a screenshot, the exact Devanagari Unicode input string, the font style (`Regular`, `Mono`, etc.), and the application used (MS Word, Notepad++, VS Code, browser).
2. **Conjunct & Shaping Testing:** Test complex Bodo and Sanskrit-loan conjuncts and report any anchor collision or clipping in Windows DirectWrite, HarfBuzz, LibreOffice, or Android.
3. **Keyboard & IME Improvements:** Submit pull requests for `typing/python_ime/Typing_IME.pyw`, Keyman `.kmn` layouts, or macOS/Linux IBus/Fcitx5 support.
4. **Educational Worksheets:** Contribute Bodo reading passages, vocabulary sheets, or classroom exercises built on the `v1.0.0` Devanagari standard.

## Pull Request Checklist

* Verify all `Typing_IME.pyw` edits pass `python typing/python_ime/Typing_IME.pyw --test`.
* Keep PowerShell scripts strictly ASCII-safe for Windows PowerShell 5.1 & 7+ compatibility.
* Keep all text files UTF-8 encoded without BOM (except `.ahk` UTF-8-SIG where needed by AutoHotkey).
