; Deodhai BDAI Standard Devanagari INSCRIPT Typer (AutoHotkey v2.0) — v1.1
; 100% Matching Windows Hindi Traditional / Bodo INSCRIPT (a=ो A=ओ, b=व, e=ा E=आ)
; Hotkey: Ctrl+Alt+D or F8 to Toggle ON/OFF | Ctrl+Alt+' -> literal ' (बर')

#Requires AutoHotkey v2.0
#SingleInstance Force
SendMode "Input"

global Enabled := true, LastWasDanda := false
global MapInscript := Map(
    "`",Chr(0x094A), "~",Chr(0x0912), "!",Chr(0x090D), "@",Chr(0x0945),
    "#",Chr(0x094D).Chr(0x0930), "$",Chr(0x0930).Chr(0x094D), "%",Chr(0x091C).Chr(0x094D).Chr(0x091E),
    "^",Chr(0x0924).Chr(0x094D).Chr(0x0930), "&",Chr(0x0915).Chr(0x094D).Chr(0x0937), "*",Chr(0x0936).Chr(0x094D).Chr(0x0930),
    "_",Chr(0x0903), "=",Chr(0x0943), "+",Chr(0x090B),
    "q",Chr(0x094C), "Q",Chr(0x0914), "w",Chr(0x0948), "W",Chr(0x0910), "e",Chr(0x093E), "E",Chr(0x0906),
    "r",Chr(0x0940), "R",Chr(0x0908), "t",Chr(0x0942), "T",Chr(0x090A), "y",Chr(0x092C), "Y",Chr(0x092D),
    "u",Chr(0x0939), "U",Chr(0x0919), "i",Chr(0x0917), "I",Chr(0x0918), "o",Chr(0x0926), "O",Chr(0x0927),
    "p",Chr(0x091C), "P",Chr(0x091D), "[",Chr(0x0921), "{",Chr(0x0922), "]",Chr(0x093C), "}",Chr(0x091E),
    "\",Chr(0x0949), "|",Chr(0x0911),
    "a",Chr(0x094B), "A",Chr(0x0913), "s",Chr(0x0947), "S",Chr(0x090F), "d",Chr(0x094D), "D",Chr(0x0905),
    "f",Chr(0x093F), "F",Chr(0x0907), "g",Chr(0x0941), "G",Chr(0x0909), "h",Chr(0x092A), "H",Chr(0x092B),
    "j",Chr(0x0930), "J",Chr(0x0931), "k",Chr(0x0915), "K",Chr(0x0916), "l",Chr(0x0924), "L",Chr(0x0925),
    ";",Chr(0x091A), ":",Chr(0x091B), "'",Chr(0x091F), '"',Chr(0x0920),
    "z",Chr(0x0946), "Z",Chr(0x090E), "x",Chr(0x0902), "X",Chr(0x0901), "c",Chr(0x092E), "C",Chr(0x0923),
    "v",Chr(0x0928), "V",Chr(0x0929), "b",Chr(0x0935), "B",Chr(0x0934), "n",Chr(0x0932), "N",Chr(0x0933),
    "m",Chr(0x0938), "M",Chr(0x0936), "<",Chr(0x0937), ">",Chr(0x0964), "/",Chr(0x092F), "?",Chr(0x095F)
)

global HudGui := Gui("+AlwaysOnTop -Caption +ToolWindow +E0x08000000 +Border")
HudGui.BackColor := "28587B"
HudGui.SetFont("s9 Bold cFFFFFF", "Segoe UI")
global HudText := HudGui.AddText("x8 y5 w235 Center", "DEODHAI INSCRIPT: ON [Ctrl+Alt+D]")
UpdateHud() {
    global Enabled, HudGui, HudText
    HudGui.BackColor := Enabled ? "28587B" : "4A4A4A"
    HudText.Value := Enabled ? "DEODHAI INSCRIPT: ON [Ctrl+Alt+D]" : "DEODHAI INSCRIPT: OFF [Ctrl+Alt+D]"
    MonitorGetWorkArea(, &wl, &wt, &wr, &wb)
    HudGui.Show("NoActivate x" (wr - 262) " y" (wb - 38) " w250 h28")
}
A_TrayMenu.Delete()
A_TrayMenu.Add("Toggle Deodhai INSCRIPT (Ctrl+Alt+D)", (*) => ToggleOn())
A_TrayMenu.Add("Exit", (*) => ExitApp())
UpdateHud()

ToggleOn() {
    global Enabled, LastWasDanda
    Enabled := !Enabled, LastWasDanda := false
    UpdateHud()
}
^!d::ToggleOn()
F8::ToggleOn()
^!'::SendText("'")

#HotIf Enabled
~Space::global LastWasDanda := false
~Enter::global LastWasDanda := false
~BackSpace::global LastWasDanda := false

$a::EmitKey("a")
$+a::EmitKey("A")
$b::EmitKey("b")
$+b::EmitKey("B")
$c::EmitKey("c")
$+c::EmitKey("C")
$d::EmitKey("d")
$+d::EmitKey("D")
$e::EmitKey("e")
$+e::EmitKey("E")
$f::EmitKey("f")
$+f::EmitKey("F")
$g::EmitKey("g")
$+g::EmitKey("G")
$h::EmitKey("h")
$+h::EmitKey("H")
$i::EmitKey("i")
$+i::EmitKey("I")
$j::EmitKey("j")
$+j::EmitKey("J")
$k::EmitKey("k")
$+k::EmitKey("K")
$l::EmitKey("l")
$+l::EmitKey("L")
$m::EmitKey("m")
$+m::EmitKey("M")
$n::EmitKey("n")
$+n::EmitKey("N")
$o::EmitKey("o")
$+o::EmitKey("O")
$p::EmitKey("p")
$+p::EmitKey("P")
$q::EmitKey("q")
$+q::EmitKey("Q")
$r::EmitKey("r")
$+r::EmitKey("R")
$s::EmitKey("s")
$+s::EmitKey("S")
$t::EmitKey("t")
$+t::EmitKey("T")
$u::EmitKey("u")
$+u::EmitKey("U")
$v::EmitKey("v")
$+v::EmitKey("V")
$w::EmitKey("w")
$+w::EmitKey("W")
$x::EmitKey("x")
$+x::EmitKey("X")
$y::EmitKey("y")
$+y::EmitKey("Y")
$z::EmitKey("z")
$+z::EmitKey("Z")

$`::EmitKey("`")
$+`::EmitKey("~")
$+1::EmitKey("!")
$+2::EmitKey("@")
$+3::EmitKey("#")
$+4::EmitKey("$")
$+5::EmitKey("%")
$+6::EmitKey("^")
$+7::EmitKey("&")
$+8::EmitKey("*")
$+-::EmitKey("_")
$=::EmitKey("=")
$+=::EmitKey("+")
$[::EmitKey("[")
$+[::EmitKey("{")
$]::EmitKey("]")
$+]::EmitKey("}")
$\::EmitKey("\")
$+\::EmitKey("|")
$;::EmitKey(";")
$+;::EmitKey(":")
$'::EmitKey("'")
$+'::EmitKey('"')
$+,::EmitKey("<")
$+.::EmitKey(">")
$/::EmitKey("/")
$+/::EmitKey("?")
#HotIf

EmitKey(ch) {
    global MapInscript, LastWasDanda
    if (GetKeyState("CapsLock", "T") && RegExMatch(ch, "^[a-zA-Z]$"))
        ch := (ch == StrLower(ch)) ? StrUpper(ch) : StrLower(ch)
    if (ch == ">" && LastWasDanda) {
        Send("{BS 1}")
        SendText(Chr(0x0965))
        LastWasDanda := false
        return
    }
    if (MapInscript.Has(ch)) {
        SendText(MapInscript[ch])
        LastWasDanda := (ch == ">")
    }
}
