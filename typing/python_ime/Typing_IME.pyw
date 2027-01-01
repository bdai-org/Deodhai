#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Deodhai BDAI System-Wide Windows IME (Typing_IME.pyw) — v1.1 (INSCRIPT + Phonetic)
==================================================================================
Organization : Bodo Digital Archive Initiative (BDAI Organization)
Author       : Anjay Daimary
Target Font  : Deodhai BDAI v1.0 (100% Devanagari Unicode U+0900-U+097F)
Dependencies : ZERO external packages (100% Python 3 Standard Library)

Matches official Indian Standard Devanagari INSCRIPT (identical to Windows
Hindi Traditional / Bodo INSCRIPT keyboards used with Hind, Mangal & Noto):
  a / A -> ो / ओ     b / B -> व / ऴ     e / E -> ा / आ
  d / D -> ् / अ     f / F -> ि / इ     r / R -> ी / ई
  g / G -> ु / उ     t / T -> ू / ऊ     s / S -> े / ए
  w / W -> ै / ऐ     q / Q -> ौ / औ     k / K -> क / ख
  y / Y -> ब / भ     c / C -> म / ण     v / V -> न / ऩ
  j / J -> र / ऱ     n / N -> ल / ळ     m / M -> स / श
  h / H -> प / फ     l / L -> त / थ     o / O -> द / ध
  p / P -> ज / झ     i / I -> ग / घ     u / U -> ह / ङ
  x / X -> ं / ँ     / / ? -> य / य़     > / >> -> । / ॥
  Shift+2 (@) -> ॅ (Bodo w-kar /ɯ/)     Shift+3..8 -> ्र र् ज्ञ त्र क्ष श्र

ALSO includes built-in Roman Phonetic mode (toggle anytime with Ctrl+Alt+L)!

Global Hotkeys:
  Ctrl + Alt + D  (or F8) : Toggle Deodhai IME ON / ENGLISH OFF
  Ctrl + Alt + L          : Switch Layout (INSCRIPT <-> PHONETIC)
  Ctrl + Alt + K          : Show / Hide Clickable Keypad & Keymap
  Ctrl + Alt + Q          : Quit Typing_IME cleanly
"""

import sys
import os
import threading
import queue
import ctypes

APP_TITLE = "Deodhai BDAI IME v1.1 (INSCRIPT + Phonetic)"
BDAI_EXTRA_INFO = 0x42444149


# ============================================================================
# 1A. STANDARD INDIAN DEVANAGARI INSCRIPT ENGINE (MATCHES WINDOWS KBDINDEV)
# ============================================================================
class DevanagariInscriptEngine:
    """
    100% Standard BIS / Windows Devanagari INSCRIPT (Hindi Traditional / Bodo INSCRIPT)
    key-to-Unicode map, plus convenience >> -> ॥ (double danda) and international 0-9 digits.
    """

    INSCRIPT_MAP = {
        # Number row (unshifted 0-9 pass through as harmonized 1234567890!)
        '`': '\u094A', '~': '\u0912',   # ॊ / ऒ
        '!': '\u090D',                  # ऍ (candra e)
        '@': '\u0945',                  # ॅ (Bodo w-kar /ɯ/ candra e matra)
        '#': '\u094D\u0930',            # ्र (Ra-phala)
        '$': '\u0930\u094D',            # र् (Reph)
        '%': '\u091C\u094D\u091E',      # ज्ञ (Akhand jnya)
        '^': '\u0924\u094D\u0930',      # त्र (tra)
        '&': '\u0915\u094D\u0937',      # क्ष (Akhand ksha)
        '*': '\u0936\u094D\u0930',      # श्र (shra)
        '_': '\u0903',                  # ः (visarga)
        '=': '\u0943', '+': '\u090B',   # ृ / ऋ

        # Top row (Q..P, [ ] \)
        'q': '\u094C', 'Q': '\u0914',   # ौ / औ
        'w': '\u0948', 'W': '\u0910',   # ै / ऐ
        'e': '\u093E', 'E': '\u0906',   # ा / आ
        'r': '\u0940', 'R': '\u0908',   # ी / ई
        't': '\u0942', 'T': '\u090A',   # ू / ऊ
        'y': '\u092C', 'Y': '\u092D',   # ब / भ
        'u': '\u0939', 'U': '\u0919',   # ह / ङ
        'i': '\u0917', 'I': '\u0918',   # ग / घ
        'o': '\u0926', 'O': '\u0927',   # द / ध
        'p': '\u091C', 'P': '\u091D',   # ज / झ
        '[': '\u0921', '{': '\u0922',   # ड / ढ
        ']': '\u093C', '}': '\u091E',   # ़ (nukta) / ञ
        '\\': '\u0949', '|': '\u0911',  # ॉ / ऑ

        # Home row (A..L, ; ')
        'a': '\u094B', 'A': '\u0913',   # ो / ओ
        's': '\u0947', 'S': '\u090F',   # े / ए
        'd': '\u094D', 'D': '\u0905',   # ् (halant) / अ
        'f': '\u093F', 'F': '\u0907',   # ि / इ
        'g': '\u0941', 'G': '\u0909',   # ु / उ
        'h': '\u092A', 'H': '\u092B',   # प / फ
        'j': '\u0930', 'J': '\u0931',   # र / ऱ
        'k': '\u0915', 'K': '\u0916',   # क / ख
        'l': '\u0924', 'L': '\u0925',   # त / थ
        ';': '\u091A', ':': '\u091B',   # च / छ
        "'": '\u091F', '"': '\u0920',   # ट / ठ

        # Bottom row (Z..M, , . /)
        'z': '\u0946', 'Z': '\u090E',   # ॆ / ऎ
        'x': '\u0902', 'X': '\u0901',   # ं (anusvara) / ँ (candrabindu)
        'c': '\u092E', 'C': '\u0923',   # म / ण
        'v': '\u0928', 'V': '\u0929',   # न / ऩ
        'b': '\u0935', 'B': '\u0934',   # व / ऴ
        'n': '\u0932', 'N': '\u0933',   # ल / ळ
        'm': '\u0938', 'M': '\u0936',   # स / श
        '<': '\u0937',                  # ष
        '>': '\u0964',                  # । (danda; pressing > twice -> ॥)
        '/': '\u092F', '?': '\u095F',   # य / य़
    }

    def __init__(self):
        self.prev_cp = 0
        self.recent_text = ""

    def reset(self):
        self.prev_cp = 0

    def note_external_char(self, ch):
        self.reset()
        if ch == "\b":
            self.recent_text = self.recent_text[:-1]
        elif ch in ("\r", "\n"):
            self.recent_text = ""
        elif ch and ch.isprintable():
            self.recent_text = (self.recent_text + ch)[-22:]

    def feed(self, ch):
        # Double Shift+. (>>) upgrades single danda । -> double danda ॥
        if ch == '>' and self.prev_cp == 0x0964:
            self.prev_cp = 0x0965
            self.recent_text = (self.recent_text[:-1] + "\u0965")[-22:]
            return (1, "\u0965")

        if ch in self.INSCRIPT_MAP:
            out = self.INSCRIPT_MAP[ch]
            self.prev_cp = ord(out[-1])
            self.recent_text = (self.recent_text + out)[-22:]
            return (0, out)

        self.note_external_char(ch)
        return None


# ============================================================================
# 1B. ROMAN PHONETIC ENGINE (OPTIONAL MODE — SWITCH VIA Ctrl+Alt+L)
# ============================================================================
class DeodhaiPhoneticEngine:
    CONSONANTS = frozenset([
        0x0915,0x0916,0x0917,0x0918,0x0919,0x091A,0x091B,0x091C,0x091D,0x091E,
        0x091F,0x0920,0x0921,0x0922,0x0923,0x0924,0x0925,0x0926,0x0927,0x0928,
        0x092A,0x092B,0x092C,0x092D,0x092E,0x092F,0x0930,0x0932,0x0935,0x0936,
        0x0937,0x0938,0x0939,0x095C,0x095D,0x095F,
    ])
    H_ASPIRATE = {
        0x0915:0x0916, 0x0917:0x0918, 0x091A:0x091B, 0x091C:0x091D,
        0x091F:0x0920, 0x0921:0x0922, 0x0924:0x0925, 0x0926:0x0927,
        0x092A:0x092B, 0x092C:0x092D, 0x0938:0x0936, 0x095C:0x095D,
    }
    MATRA_AFTER_CONS = {
        'a':0x093E,'A':0x093E,'i':0x093F,'I':0x0940,'u':0x0941,'U':0x0942,
        'e':0x0947,'E':0x0948,'o':0x094B,'O':0x094C,'w':0x0945,'W':0x0945,
        '/':0x094D,'q':0x094D,
    }
    BASE_MAP = {
        'a':0x0905,'A':0x0906,'i':0x0907,'I':0x0908,'u':0x0909,'U':0x090A,
        'e':0x090F,'E':0x0910,'o':0x0913,'O':0x0914,'W':0x0945,
        'k':0x0915,'K':0x0916,'g':0x0917,'G':0x0918,'c':0x091A,'C':0x091B,
        'j':0x091C,'z':0x091C,'Z':0x091D,'J':0x091E,'T':0x091F,'D':0x0921,'N':0x0923,
        't':0x0924,'d':0x0926,'n':0x0928,'p':0x092A,'P':0x092B,'f':0x092B,'F':0x092B,
        'b':0x092C,'B':0x092D,'V':0x092D,'m':0x092E,'y':0x092F,'Y':0x095F,
        'r':0x0930,'R':0x095C,'l':0x0932,'L':0x090C,'v':0x0935,'S':0x0937,
        's':0x0938,'h':0x0939,'H':0x0903,'M':0x0902,':':0x0903,'^':0x0901,
        'Q':0x093D,'q':0x094D,'/':0x094D,
    }
    DEAD_MAP = {
        'l':0x090C,'t':0x093D,'n':0x091E,'a':0x0905,'A':0x0906,'i':0x0907,'I':0x0908,
        'u':0x0909,'U':0x090A,'e':0x090F,'o':0x0913,'O':0x0949,
        '1':0x0960,'2':0x0961,'3':0x0972,'4':0xE00F,
    }
    HANDLED = frozenset("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ./:^`")

    def __init__(self):
        self.dead_mode = False
        self.prev_cp = 0
        self.prev_prev_cp = 0
        self.recent_text = ""

    def reset(self):
        self.dead_mode = False
        self.prev_cp = 0
        self.prev_prev_cp = 0

    def note_external_char(self, ch):
        self.reset()
        if ch == "\b": self.recent_text = self.recent_text[:-1]
        elif ch in ("\r", "\n"): self.recent_text = ""
        elif ch and ch.isprintable(): self.recent_text = (self.recent_text + ch)[-22:]

    def _commit(self, text, new_cp, backspaces=0):
        if backspaces > 0:
            if backspaces == 1: self.prev_cp = new_cp
            else: self.prev_prev_cp = 0; self.prev_cp = new_cp
            if len(self.recent_text) >= backspaces: self.recent_text = self.recent_text[:-backspaces]
        else:
            self.prev_prev_cp = self.prev_cp; self.prev_cp = new_cp
        self.recent_text = (self.recent_text + text)[-22:]
        return (backspaces, text)

    def feed(self, ch):
        if self.dead_mode:
            self.dead_mode = False
            if ch in ('r', 'R'):
                cp = 0x0943 if (self.prev_cp in self.CONSONANTS) else 0x090B
                return self._commit(chr(cp), cp)
            if ch in self.DEAD_MAP:
                cp = self.DEAD_MAP[ch]; return self._commit(chr(cp), cp)
            if ch in ('.', '`', '/', '^', ':'):
                self.reset(); self.recent_text = (self.recent_text + ch)[-22:]; return (0, ch)
        if ch == '`': self.dead_mode = True; return (0, "")
        if ch not in self.HANDLED: self.note_external_char(ch); return None

        if ch == 'h' and self.prev_prev_cp == 0x0915 and self.prev_cp == 0x0938:
            return self._commit("\u0915\u094D\u0937", 0x0937, backspaces=2)
        if ch == 'h' and self.prev_cp in self.H_ASPIRATE:
            cp = self.H_ASPIRATE[self.prev_cp]; return self._commit(chr(cp), cp, backspaces=1)
        if ch == 'g' and self.prev_cp == 0x0928: return self._commit("\u0919", 0x0919, backspaces=1)
        if ch == 'g' and self.prev_cp == 0x0923: return self._commit("\u0902", 0x0902, backspaces=1)
        if ch == 'y' and self.prev_cp == 0x0923: return self._commit("\u091E", 0x091E, backspaces=1)
        if ch == 'y' and self.prev_cp == 0x092F: return self._commit("\u095F", 0x095F, backspaces=1)
        if self.prev_cp == 0x093E and ch == 'a': return (0, "")
        if self.prev_cp == 0x093E and ch == 'i': return self._commit("\u0948", 0x0948, backspaces=1)
        if self.prev_cp == 0x093E and ch == 'u': return self._commit("\u094C", 0x094C, backspaces=1)
        if self.prev_cp == 0x093F and ch == 'i': return self._commit("\u0940", 0x0940, backspaces=1)
        if self.prev_cp == 0x0941 and ch == 'u': return self._commit("\u0942", 0x0942, backspaces=1)
        if self.prev_cp == 0x094D and ch == 'R': return self._commit("\u0943", 0x0943, backspaces=1)
        if self.prev_cp in self.CONSONANTS and ch in self.MATRA_AFTER_CONS:
            cp = self.MATRA_AFTER_CONS[ch]; return self._commit(chr(cp), cp)
        if self.prev_cp == 0x0905 and ch == 'a': return self._commit("\u0906", 0x0906, backspaces=1)
        if self.prev_cp == 0x0905 and ch == 'i': return self._commit("\u0910", 0x0910, backspaces=1)
        if self.prev_cp == 0x0905 and ch == 'u': return self._commit("\u0914", 0x0914, backspaces=1)
        if self.prev_cp == 0x0907 and ch == 'i': return self._commit("\u0908", 0x0908, backspaces=1)
        if self.prev_cp == 0x0909 and ch == 'u': return self._commit("\u090A", 0x090A, backspaces=1)
        if ch == '.':
            if self.prev_cp == 0x0964: return self._commit("\u0965", 0x0965, backspaces=1)
            if self.prev_cp == 0x0965:
                self.reset(); self.recent_text = (self.recent_text[:-1] + "...")[-22:]; return (1, "...")
            return self._commit("\u0964", 0x0964)
        if ch == 'w': return self._commit("\u0905\u0945", 0x0945)
        if ch in ('x', 'X'): return self._commit("\u0915\u094D\u0937", 0x0937)
        if ch in self.BASE_MAP:
            cp = self.BASE_MAP[ch]; return self._commit(chr(cp), cp)
        self.note_external_char(ch)
        return None


def run_self_tests():
    # 1. Standard Devanagari INSCRIPT tests (including user's exact examples A=ो/ओ, B=व, E=ा/आ!)
    inscript_cases = [
        ("aA",      "ोओ"),
        ("b",       "व"),
        ("eE",      "ाआ"),
        ("dD",      "्अ"),
        ("kK",      "कख"),
        ("cape x",  "मोजा ं"),
        ("capex",   "मोजां"),     # c=म, a=ो, p=ज, e=ा, x=ं -> मोजां!
        ("yd/eb",   "ब्याव"),     # y=ब, d=्, /=य, e=ा, b=व -> ब्याव!
        ("kdje",    "क्रा"),      # k=क, d=्, j=र, e=ा -> क्रा!
        ("k#e",     "क्रा"),      # k=क, #=्र, e=ा -> क्रा!
        ("majdia",  "सोर्गो"),    # m=स, a=ो, j=र, d=्, i=ग, a=ो -> सोर्गो!
        ("mdbjdi",  "स्वर्ग"),    # m=स, d=्, b=व, j=र, d=्, i=ग -> स्वर्ग!
        ("k@ > >>", "कॅ । ॥"),    # k=क, @=ॅ (Bodo w-kar), >=।, >>=॥
        ("& % ^ *", "क्ष ज्ञ त्र श्र"),
        ("Kgngcye/", "खुलुमबाय"), # K=ख, g=ु, n=ल, g=ु, c=म, y=ब, e=ा, /=य -> खुलुमबाय!
        ("osAOeF",  "देओधाइ"),    # o=द, s=े, A=ओ, O=ध, e=ा, F=इ -> देओधाइ!
        ("2027",    "2027"),
    ]
    for seq, exp in inscript_cases:
        eng = DevanagariInscriptEngine()
        buf = []
        for ch in seq:
            if ch == ' ': eng.note_external_char(' '); buf.append(' '); continue
            res = eng.feed(ch)
            if res is None: buf.append(ch)
            else:
                bs, txt = res
                for _ in range(bs):
                    if buf: buf.pop()
                buf.extend(list(txt))
        got = "".join(buf)
        assert got == exp, f"INSCRIPT FAIL for '{seq}': got {repr(got)}, expected {repr(exp)}"

    # 2. Phonetic mode tests
    phonetic_cases = [
        ("br'", "बर'"), ("mojaM", "मोजां"), ("b/yav", "ब्याव"),
        ("k/ra", "क्रा"), ("sor/go", "सोर्गो"), ("s/vr/g", "स्वर्ग"),
        ("ksh j/J ca^", "क्ष ज्ञ चाँ"),
    ]
    for seq, exp in phonetic_cases:
        eng = DeodhaiPhoneticEngine()
        buf = []
        for ch in seq:
            if ch == ' ': eng.note_external_char(' '); buf.append(' '); continue
            res = eng.feed(ch)
            if res is None: buf.append(ch)
            else:
                bs, txt = res
                for _ in range(bs):
                    if buf: buf.pop()
                buf.extend(list(txt))
        got = "".join(buf)
        assert got == exp, f"PHONETIC FAIL for '{seq}': got {repr(got)}, expected {repr(exp)}"

    print(f"PASS: All {len(inscript_cases)} Standard Devanagari INSCRIPT + {len(phonetic_cases)} Phonetic tests passed!")


# ============================================================================
# 2. WINDOWS 10 / 11 LOW-LEVEL HOOK & DUAL-MODE TOOLBAR (INSCRIPT / PHONETIC)
# ============================================================================
if sys.platform == "win32":
    from ctypes import wintypes

    user32 = ctypes.WinDLL("user32", use_last_error=True)
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

    ULONG_PTR = ctypes.c_uint64 if ctypes.sizeof(ctypes.c_void_p) == 8 else ctypes.c_uint32
    LRESULT = ctypes.c_ssize_t
    WPARAM = ctypes.c_size_t
    LPARAM = ctypes.c_ssize_t

    WH_KEYBOARD_LL = 13
    WM_KEYDOWN = 0x0100
    WM_SYSKEYDOWN = 0x0104
    WM_QUIT = 0x0012
    LLKHF_INJECTED = 0x10
    INPUT_KEYBOARD = 1
    KEYEVENTF_KEYUP = 0x0002
    KEYEVENTF_UNICODE = 0x0004

    VK_BACK, VK_TAB, VK_RETURN = 0x08, 0x09, 0x0D
    VK_SHIFT, VK_CONTROL, VK_MENU, VK_CAPITAL, VK_ESCAPE, VK_SPACE = 0x10, 0x11, 0x12, 0x14, 0x1B, 0x20
    VK_LEFT, VK_UP, VK_RIGHT, VK_DOWN = 0x25, 0x26, 0x27, 0x28
    VK_HOME, VK_END, VK_DELETE = 0x24, 0x23, 0x2E
    VK_LWIN, VK_RWIN, VK_F8 = 0x5B, 0x5C, 0x77
    VK_OEM_1, VK_OEM_PLUS, VK_OEM_COMMA, VK_OEM_MINUS = 0xBA, 0xBB, 0xBC, 0xBD
    VK_OEM_PERIOD, VK_OEM_2, VK_OEM_3 = 0xBE, 0xBF, 0xC0
    VK_OEM_4, VK_OEM_5, VK_OEM_6, VK_OEM_7 = 0xDB, 0xDC, 0xDD, 0xDE

    GWL_EXSTYLE = -20
    WS_EX_TOPMOST = 0x00000008
    WS_EX_TOOLWINDOW = 0x00000080
    WS_EX_NOACTIVATE = 0x08000000

    class KBDLLHOOKSTRUCT(ctypes.Structure):
        _fields_ = [("vkCode", wintypes.DWORD), ("scanCode", wintypes.DWORD), ("flags", wintypes.DWORD), ("time", wintypes.DWORD), ("dwExtraInfo", ULONG_PTR)]
    class MOUSEINPUT(ctypes.Structure):
        _fields_ = [("dx", wintypes.LONG), ("dy", wintypes.LONG), ("mouseData", wintypes.DWORD), ("dwFlags", wintypes.DWORD), ("time", wintypes.DWORD), ("dwExtraInfo", ULONG_PTR)]
    class KEYBDINPUT(ctypes.Structure):
        _fields_ = [("wVk", wintypes.WORD), ("wScan", wintypes.WORD), ("dwFlags", wintypes.DWORD), ("time", wintypes.DWORD), ("dwExtraInfo", ULONG_PTR)]
    class HARDWAREINPUT(ctypes.Structure):
        _fields_ = [("uMsg", wintypes.DWORD), ("wParamL", wintypes.WORD), ("wParamH", wintypes.WORD)]
    class _INPUTunion(ctypes.Union):
        _fields_ = [("mi", MOUSEINPUT), ("ki", KEYBDINPUT), ("hi", HARDWAREINPUT)]
    class INPUT(ctypes.Structure):
        _fields_ = [("type", wintypes.DWORD), ("union", _INPUTunion)]

    HOOKPROC = ctypes.WINFUNCTYPE(LRESULT, ctypes.c_int, WPARAM, LPARAM)
    user32.SetWindowsHookExW.argtypes = [ctypes.c_int, HOOKPROC, wintypes.HMODULE, wintypes.DWORD]
    user32.SetWindowsHookExW.restype = wintypes.HHOOK
    user32.CallNextHookEx.argtypes = [wintypes.HHOOK, ctypes.c_int, WPARAM, LPARAM]
    user32.CallNextHookEx.restype = LRESULT
    user32.UnhookWindowsHookEx.argtypes = [wintypes.HHOOK]
    user32.UnhookWindowsHookEx.restype = wintypes.BOOL
    user32.GetMessageW.argtypes = [ctypes.POINTER(wintypes.MSG), wintypes.HWND, wintypes.UINT, wintypes.UINT]
    user32.GetMessageW.restype = wintypes.BOOL
    user32.PostThreadMessageW.argtypes = [wintypes.DWORD, wintypes.UINT, WPARAM, LPARAM]
    user32.PostThreadMessageW.restype = wintypes.BOOL
    user32.SendInput.argtypes = [wintypes.UINT, ctypes.POINTER(INPUT), ctypes.c_int]
    user32.SendInput.restype = wintypes.UINT
    user32.GetAsyncKeyState.argtypes = [ctypes.c_int]
    user32.GetAsyncKeyState.restype = wintypes.SHORT
    user32.GetKeyState.argtypes = [ctypes.c_int]
    user32.GetKeyState.restype = wintypes.SHORT
    user32.GetForegroundWindow.argtypes = []
    user32.GetForegroundWindow.restype = wintypes.HWND
    user32.GetParent.argtypes = [wintypes.HWND]
    user32.GetParent.restype = wintypes.HWND
    user32.MessageBoxW.argtypes = [wintypes.HWND, wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.UINT]
    user32.MessageBoxW.restype = ctypes.c_int
    kernel32.CreateMutexW.argtypes = [ctypes.c_void_p, wintypes.BOOL, wintypes.LPCWSTR]
    kernel32.CreateMutexW.restype = wintypes.HANDLE
    kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
    kernel32.CloseHandle.restype = wintypes.BOOL
    kernel32.GetCurrentThreadId.argtypes = []
    kernel32.GetCurrentThreadId.restype = wintypes.DWORD

    SHIFTED_DIGITS = {'1':'!','2':'@','3':'#','4':'$','5':'%','6':'^','7':'&','8':'*','9':'(','0':')'}
    OEM_MAP = {
        VK_OEM_3: ('`', '~'), VK_OEM_MINUS: ('-', '_'), VK_OEM_PLUS: ('=', '+'),
        VK_OEM_4: ('[', '{'), VK_OEM_6: (']', '}'), VK_OEM_5: ('\\', '|'),
        VK_OEM_1: (';', ':'), VK_OEM_7: ("'", '"'),
        VK_OEM_COMMA: (',', '<'), VK_OEM_PERIOD: ('.', '>'), VK_OEM_2: ('/', '?'),
    }

    def vk_to_ascii_full(vk, shift_down, caps_on):
        if 0x41 <= vk <= 0x5A:
            ch = chr(vk)
            return ch if (shift_down ^ caps_on) else ch.lower()
        if 0x30 <= vk <= 0x39:
            d = chr(vk)
            return SHIFTED_DIGITS[d] if shift_down else d
        if vk in OEM_MAP:
            lo, hi = OEM_MAP[vk]
            return hi if shift_down else lo
        return None

    def send_unicode_atomic(backspaces, text):
        events = []
        for _ in range(backspaces):
            d = INPUT(type=INPUT_KEYBOARD); d.union.ki = KEYBDINPUT(wVk=VK_BACK, wScan=0, dwFlags=0, time=0, dwExtraInfo=BDAI_EXTRA_INFO)
            u = INPUT(type=INPUT_KEYBOARD); u.union.ki = KEYBDINPUT(wVk=VK_BACK, wScan=0, dwFlags=KEYEVENTF_KEYUP, time=0, dwExtraInfo=BDAI_EXTRA_INFO)
            events.extend([d, u])
        if text:
            raw = text.encode("utf-16-le")
            for i in range(0, len(raw), 2):
                cu = raw[i] | (raw[i + 1] << 8)
                d = INPUT(type=INPUT_KEYBOARD); d.union.ki = KEYBDINPUT(wVk=0, wScan=cu, dwFlags=KEYEVENTF_UNICODE, time=0, dwExtraInfo=BDAI_EXTRA_INFO)
                u = INPUT(type=INPUT_KEYBOARD); u.union.ki = KEYBDINPUT(wVk=0, wScan=cu, dwFlags=KEYEVENTF_UNICODE | KEYEVENTF_KEYUP, time=0, dwExtraInfo=BDAI_EXTRA_INFO)
                events.extend([d, u])
        if events:
            arr = (INPUT * len(events))(*events)
            user32.SendInput(len(events), arr, ctypes.sizeof(INPUT))

    def make_window_noactivate(hwnd):
        try:
            top_hwnd = user32.GetParent(hwnd) or hwnd
            if ctypes.sizeof(ctypes.c_void_p) == 8:
                get_wl, set_wl = user32.GetWindowLongPtrW, user32.SetWindowLongPtrW
                get_wl.argtypes = [wintypes.HWND, ctypes.c_int]; get_wl.restype = ctypes.c_ssize_t
                set_wl.argtypes = [wintypes.HWND, ctypes.c_int, ctypes.c_ssize_t]; set_wl.restype = ctypes.c_ssize_t
            else:
                get_wl, set_wl = user32.GetWindowLongW, user32.SetWindowLongW
                get_wl.argtypes = [wintypes.HWND, ctypes.c_int]; get_wl.restype = ctypes.c_long
                set_wl.argtypes = [wintypes.HWND, ctypes.c_int, ctypes.c_long]; set_wl.restype = ctypes.c_long
            ex = get_wl(top_hwnd, GWL_EXSTYLE) | WS_EX_NOACTIVATE | WS_EX_TOPMOST | WS_EX_TOOLWINDOW
            set_wl(top_hwnd, GWL_EXSTYLE, ex)
        except Exception:
            pass

    class WindowsKeyboardHook(threading.Thread):
        RESET_VKS = frozenset([VK_SPACE, VK_RETURN, VK_TAB, VK_ESCAPE, VK_BACK, VK_DELETE, VK_LEFT, VK_RIGHT, VK_UP, VK_DOWN, VK_HOME, VK_END])

        def __init__(self, ui_queue):
            super().__init__(daemon=True)
            self.ui_queue = ui_queue
            self.engines = {
                "INSCRIPT": DevanagariInscriptEngine(),
                "PHONETIC": DeodhaiPhoneticEngine(),
            }
            self.layout = "INSCRIPT"  # Default: 100% Standard Windows Devanagari INSCRIPT!
            self.enabled = True
            self.hook_handle = self.thread_id = self.last_hwnd = self._hook_proc_ref = self.hook_error = None
            self._ready = threading.Event()

        @property
        def engine(self):
            return self.engines[self.layout]

        def toggle_enabled(self):
            self.enabled = not self.enabled
            self.engine.reset()
            self.ui_queue.put(("state", self.enabled, self.layout, self.engine.recent_text))

        def toggle_layout(self):
            self.layout = "PHONETIC" if self.layout == "INSCRIPT" else "INSCRIPT"
            self.engine.reset()
            self.ui_queue.put(("state", self.enabled, self.layout, self.engine.recent_text))

        def stop(self):
            if self.thread_id:
                user32.PostThreadMessageW(self.thread_id, WM_QUIT, 0, 0)

        def _callback(self, nCode, wParam, lParam):
            if nCode >= 0:
                kb = ctypes.cast(lParam, ctypes.POINTER(KBDLLHOOKSTRUCT)).contents
                if (kb.flags & LLKHF_INJECTED) or (kb.dwExtraInfo == BDAI_EXTRA_INFO):
                    return user32.CallNextHookEx(self.hook_handle, nCode, wParam, lParam)
                if wParam in (WM_KEYDOWN, WM_SYSKEYDOWN):
                    vk = kb.vkCode
                    ctrl = bool(user32.GetAsyncKeyState(VK_CONTROL) & 0x8000)
                    alt = bool(user32.GetAsyncKeyState(VK_MENU) & 0x8000)
                    win = bool((user32.GetAsyncKeyState(VK_LWIN) & 0x8000) or (user32.GetAsyncKeyState(VK_RWIN) & 0x8000))
                    shift = bool(user32.GetAsyncKeyState(VK_SHIFT) & 0x8000)
                    caps = bool(user32.GetKeyState(VK_CAPITAL) & 0x0001)

                    if vk == VK_F8 and not ctrl and not alt and not win:
                        self.toggle_enabled(); return 1
                    if ctrl and alt and not win:
                        if vk == ord('D'): self.toggle_enabled(); return 1
                        if vk == ord('L'): self.toggle_layout(); return 1
                        if vk == ord('K'): self.ui_queue.put(("keypad", None, None, None)); return 1
                        if vk == ord('Q'): self.ui_queue.put(("quit", None, None, None)); return 1
                        # Bodo glottal tone apostrophe helper in INSCRIPT: Ctrl+Alt+' -> literal '
                        if vk == VK_OEM_7 and self.enabled:
                            send_unicode_atomic(0, "'")
                            self.engine.note_external_char("'")
                            self.ui_queue.put(("preview", self.enabled, self.layout, self.engine.recent_text))
                            return 1

                    if self.enabled:
                        fg = user32.GetForegroundWindow()
                        if fg != self.last_hwnd:
                            self.last_hwnd = fg; self.engine.reset()
                        if ctrl or alt or win:
                            self.engine.reset(); return user32.CallNextHookEx(self.hook_handle, nCode, wParam, lParam)
                        if vk in self.RESET_VKS:
                            if vk == VK_SPACE: self.engine.note_external_char(' ')
                            elif vk == VK_BACK: self.engine.note_external_char('\b')
                            elif vk == VK_RETURN: self.engine.note_external_char('\n')
                            else: self.engine.reset()
                            self.ui_queue.put(("preview", self.enabled, self.layout, self.engine.recent_text))
                            return user32.CallNextHookEx(self.hook_handle, nCode, wParam, lParam)
                        ch = vk_to_ascii_full(vk, shift, caps)
                        if ch is not None:
                            res = self.engine.feed(ch)
                            if res is not None:
                                bs, txt = res
                                send_unicode_atomic(bs, txt)
                                self.ui_queue.put(("preview", self.enabled, self.layout, self.engine.recent_text))
                                return 1
                            else:
                                self.ui_queue.put(("preview", self.enabled, self.layout, self.engine.recent_text))
                        else:
                            if vk not in (VK_SHIFT, 0xA0, 0xA1, VK_CAPITAL):
                                self.engine.reset()
            return user32.CallNextHookEx(self.hook_handle, nCode, wParam, lParam)

        def run(self):
            self.thread_id = kernel32.GetCurrentThreadId()
            self._hook_proc_ref = HOOKPROC(self._callback)
            self.hook_handle = user32.SetWindowsHookExW(WH_KEYBOARD_LL, self._hook_proc_ref, None, 0)
            if not self.hook_handle:
                self.hook_error = ctypes.get_last_error(); self._ready.set(); return
            self._ready.set()
            msg = wintypes.MSG()
            while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
                user32.TranslateMessage(ctypes.byref(msg))
                user32.DispatchMessageW(ctypes.byref(msg))
            if self.hook_handle:
                user32.UnhookWindowsHookEx(self.hook_handle); self.hook_handle = None

    import tkinter as tk
    import tkinter.font as tkfont

    class DeodhaiIMEApp:
        def __init__(self):
            self.ui_queue = queue.Queue()
            self.hook = WindowsKeyboardHook(self.ui_queue)
            self.hook.start(); self.hook._ready.wait(timeout=3.0)
            if self.hook.hook_error:
                user32.MessageBoxW(None, f"Keyboard hook failed (error {self.hook.hook_error}).", APP_TITLE, 0x10)
                sys.exit(1)

            self.root = tk.Tk()
            self.root.title(APP_TITLE)
            self.root.overrideredirect(True)
            self.root.attributes("-topmost", True)
            self.root.configure(bg="#201e1c")
            installed = set(tkfont.families(self.root))
            self.deodhai_font = "Deodhai BDAI" if "Deodhai BDAI" in installed else "Segoe UI"
            self._drag_x = self._drag_y = 0
            self.keypad_win = None
            self._build_bar(); self._position_bottom_right()
            self.root.update_idletasks()
            make_window_noactivate(self.root.winfo_id())
            self._poll_queue()

        def _build_bar(self):
            frame = tk.Frame(self.root, bg="#201e1c", bd=1, relief="solid", highlightbackground="#5a4f44", highlightthickness=1)
            frame.pack(fill="both", expand=True)
            grip = tk.Label(frame, text="::", bg="#201e1c", fg="#a0968c", font=("Segoe UI", 9, "bold"), cursor="fleur", padx=5)
            grip.pack(side="left", fill="y")
            grip.bind("<ButtonPress-1>", lambda e: setattr(self, "_drag_x", e.x) or setattr(self, "_drag_y", e.y))
            grip.bind("<B1-Motion>", lambda e: self.root.geometry(f"+{self.root.winfo_x()+e.x-self._drag_x}+{self.root.winfo_y()+e.y-self._drag_y}"))

            self.btn_mode = tk.Button(frame, text="DEODHAI: ON", bg="#7a2e1d", fg="#ffffff", activebackground="#963924", activeforeground="#ffffff", font=("Segoe UI", 9, "bold"), bd=0, padx=9, pady=4, cursor="hand2", takefocus=0, command=self.hook.toggle_enabled)
            self.btn_mode.pack(side="left", padx=(2, 4), pady=3)

            self.btn_layout = tk.Button(frame, text="INSCRIPT", bg="#28587b", fg="#ffffff", activebackground="#336f9b", activeforeground="#ffffff", font=("Segoe UI", 8, "bold"), bd=0, padx=8, pady=4, cursor="hand2", takefocus=0, command=self.hook.toggle_layout)
            self.btn_layout.pack(side="left", padx=(0, 5), pady=3)

            self.lbl_preview = tk.Label(frame, text="देओधाइ", bg="#2d2926", fg="#f7f1e5", font=(self.deodhai_font, 12), width=13, anchor="e", padx=6, pady=2)
            self.lbl_preview.pack(side="left", padx=(0, 5), pady=3)

            tk.Button(frame, text="Keypad", bg="#3a3530", fg="#f0e8dc", activebackground="#4f4842", activeforeground="#ffffff", font=("Segoe UI", 8, "bold"), bd=0, padx=8, pady=4, cursor="hand2", takefocus=0, command=self.toggle_keypad).pack(side="left", padx=(0, 4), pady=3)
            tk.Button(frame, text="X", bg="#201e1c", fg="#b8aea2", activebackground="#8b2626", activeforeground="#ffffff", font=("Segoe UI", 8, "bold"), bd=0, padx=7, pady=4, cursor="hand2", takefocus=0, command=self.quit_app).pack(side="left", padx=(0, 3), pady=3)

        def _position_bottom_right(self):
            self.root.update_idletasks()
            w, h = self.root.winfo_reqwidth(), self.root.winfo_reqheight()
            sw, sh = self.root.winfo_screenwidth(), self.root.winfo_screenheight()
            self.root.geometry(f"{w}x{h}+{sw - w - 18}+{sh - h - 56}")

        def _inject_click(self, text):
            if not text: return
            send_unicode_atomic(0, text)
            eng = self.hook.engine
            eng.prev_cp = ord(text[-1])
            eng.recent_text = (eng.recent_text + text)[-22:]
            self.lbl_preview.config(text=eng.recent_text)

        def toggle_keypad(self):
            if self.keypad_win is not None and self.keypad_win.winfo_exists():
                self.keypad_win.destroy(); self.keypad_win = None; return
            win = tk.Toplevel(self.root)
            win.title("Deodhai BDAI Standard INSCRIPT Keypad")
            win.overrideredirect(True); win.attributes("-topmost", True); win.configure(bg="#f8f5ee")
            self.keypad_win = win
            outer = tk.Frame(win, bg="#f8f5ee", bd=1, relief="solid", highlightbackground="#7a2e1d", highlightthickness=1)
            outer.pack(fill="both", expand=True)
            hdr = tk.Frame(outer, bg="#7a2e1d"); hdr.pack(fill="x")
            tk.Label(hdr, text="  Deodhai BDAI v1.1 Standard Devanagari INSCRIPT Keypad (Ctrl+Alt+L: INSCRIPT/Phonetic)", bg="#7a2e1d", fg="#ffffff", font=("Segoe UI", 9, "bold"), pady=4).pack(side="left")
            tk.Button(hdr, text="Close", bg="#5e2114", fg="#ffffff", bd=0, padx=8, pady=3, font=("Segoe UI", 8, "bold"), cursor="hand2", takefocus=0, command=self.toggle_keypad).pack(side="right", padx=4, pady=2)
            body = tk.Frame(outer, bg="#f8f5ee", padx=8, pady=6); body.pack(fill="both", expand=True)

            # Standard INSCRIPT 3-row visual layout (click unshifted OR Shift character directly!)
            rows = [
                ("Vowels & Matras (Left Hand in INSCRIPT: a=ो A=ओ, e=ा E=आ, d=् D=अ):", [
                    ("औ","Q"), ("ौ","q"), ("ऐ","W"), ("ै","w"), ("आ","E"), ("ा","e"), ("ई","R"), ("ी","r"),
                    ("ऊ","T"), ("ू","t"), ("ओ","A"), ("ो","a"), ("ए","S"), ("े","s"), ("अ","D"), ("्","d"),
                    ("इ","F"), ("ि","f"), ("उ","G"), ("ु","g"), ("ऋ","+"), ("ृ","="), ("ॅ","@"), ("'","Alt+'"),
                ]),
                ("Consonants (Right Hand in INSCRIPT: b=व, k=क, y=ब, c=म, v=न, j=र, m=स):", [
                    ("क","k"), ("ख","K"), ("ग","i"), ("घ","I"), ("ङ","U"), ("च",";"), ("छ",":"), ("ज","p"), ("झ","P"), ("ञ","}"),
                    ("ट","'"), ("ठ",'"'), ("ड","["), ("ढ","{"), ("ण","C"), ("त","l"), ("थ","L"), ("द","o"), ("ध","O"), ("न","v"),
                    ("प","h"), ("फ","H"), ("ब","y"), ("भ","Y"), ("म","c"), ("य","/"), ("र","j"), ("ल","n"), ("व","b"), ("श","M"),
                    ("ष","<"), ("स","m"), ("ह","u"), ("क्ष","&"), ("ज्ञ","%"), ("त्र","^"), ("श्र","*"), ("ं","x"), ("ँ","X"), ("।",">"),
                ]),
            ]
            for sec_title, items in rows:
                tk.Label(body, text=sec_title, bg="#f8f5ee", fg="#7a2e1d", font=("Segoe UI", 8, "bold"), anchor="w").pack(fill="x", pady=(4, 2))
                grid = tk.Frame(body, bg="#f8f5ee"); grid.pack(fill="x")
                cols = 12 if len(items) == 24 else 10
                for idx, (ch, hint) in enumerate(items):
                    r, c = divmod(idx, cols)
                    tk.Button(grid, text=f"{ch}\n{hint}", bg="#ffffff", fg="#1a1917", activebackground="#efe6d8", font=(self.deodhai_font, 11), width=4, height=2, bd=1, relief="solid", cursor="hand2", takefocus=0, command=lambda s=ch: self._inject_click(s)).grid(row=r, column=c, padx=1, pady=1, sticky="nsew")

            tips = "INSCRIPT Examples:  capex -> मोजां  |  yd/eb -> ब्याव  |  kdje -> क्रा  |  majdia -> सोर्गो  |  mdbjdi -> स्वर्ग  |  Ctrl+Alt+' -> ' (बर')"
            tk.Label(body, text=tips, bg="#efeae0", fg="#3a3530", font=("Segoe UI", 8), pady=5, padx=6).pack(fill="x", pady=(6, 0))
            win.update_idletasks()
            kw, kh = win.winfo_reqwidth(), win.winfo_reqheight()
            sw, sh = self.root.winfo_screenwidth(), self.root.winfo_screenheight()
            win.geometry(f"{kw}x{kh}+{max(12, min(self.root.winfo_x()+self.root.winfo_width()-kw, sw-kw-12))}+{max(12, self.root.winfo_y()-kh-8)}")
            make_window_noactivate(win.winfo_id())

        def _poll_queue(self):
            try:
                while True:
                    kind, v1, v2, v3 = self.ui_queue.get_nowait()
                    if kind == "state":
                        if v1: self.btn_mode.config(text="DEODHAI: ON", bg="#7a2e1d", activebackground="#963924")
                        else: self.btn_mode.config(text="ENGLISH", bg="#4d4a46", activebackground="#635f5a")
                        self.btn_layout.config(text=v2, bg=("#28587b" if v2 == "INSCRIPT" else "#4f5b28"))
                        self.lbl_preview.config(text=v3 or ("देओधाइ" if v1 else "OFF"))
                    elif kind == "preview": self.lbl_preview.config(text=v3 or " ")
                    elif kind == "keypad": self.toggle_keypad()
                    elif kind == "quit": self.quit_app(); return
            except queue.Empty:
                pass
            self.root.after(45, self._poll_queue)

        def quit_app(self):
            self.hook.stop()
            try:
                if self.keypad_win and self.keypad_win.winfo_exists(): self.keypad_win.destroy()
            except Exception: pass
            self.root.quit(); self.root.destroy()

        def run(self):
            self.root.mainloop()


def main():
    if "--test" in sys.argv:
        run_self_tests(); return
    if sys.platform != "win32":
        print("Typing_IME.pyw is for Windows 10/11. Running self-test:")
        run_self_tests(); return

    mutex = kernel32.CreateMutexW(None, False, "Local\\BDAI_Deodhai_INSCRIPT_IME_v1_1")
    if ctypes.get_last_error() == 183:
        user32.MessageBoxW(None, "Deodhai BDAI Typing_IME (v1.1) is already running!\nCtrl+Alt+D / F8 = Toggle ON/OFF | Ctrl+Alt+L = Switch INSCRIPT/Phonetic.", APP_TITLE, 0x40)
        return
    try:
        DeodhaiIMEApp().run()
    except Exception as exc:
        user32.MessageBoxW(None, f"Error in {APP_TITLE}:\n{exc}", APP_TITLE, 0x10)
    finally:
        if mutex: kernel32.CloseHandle(mutex)


if __name__ == "__main__":
    main()
