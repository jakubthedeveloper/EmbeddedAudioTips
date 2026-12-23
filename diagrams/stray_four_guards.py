"""Four places to protect a serial console, on the way from a loose wire to the sound.

The pull-up inside the ESP32 (about 45 kOhm, ESP32 datasheet) and the whole lines are in DubVoxBox (boot_report.cpp,
console_command.cpp). The 10 kOhm outside and the light are general advice, not in the box.
"""

from sketch import SOFT, Drawing

Y = 190


def draw():
    d = Drawing(
        900, 400,
        "Four places to stop a stray letter",
        "The way from a loose serial wire to the sound, with a guard at each step. 1, the wire: take off a cable that has nothing "
        "at its other end. 2, the pin RX: a resistor to 3.3 volts, never to 5 volts, holds it high when nobody sends. The ESP32 has a weak one "
        "inside, about 45 kilohms, and a cable that leaves the board can get a second one outside, 10 kilohms. Connect it with the power off. 3, the console in the program: take only whole lines. "
        "4, the mute: show it with a light, on the screen or in the log. My box has the resistor inside the ESP32, the whole lines and the log.",
    )
    d.terminal(40, Y, "", kind="plain")
    d.wire((46, Y), (300, Y), kind="digital", arrow=True)
    d.dot(210, Y)
    d.resistor((210, 90), (210, Y - 4), "10 kΩ")
    d.terminal(210, 84, "3.3 V, never 5 V", side="right")
    d.text(40, Y - 18, "loose wire")
    d.box(377, Y, 154, 62, "RX pin", "about 45 kΩ inside", kind="digital")
    d.wire((455, Y), (506, Y), kind="digital", arrow=True)
    d.box(582, Y, 150, 62, "console", "reads commands", kind="analog")
    d.wire((658, Y), (720, Y), kind="digital", arrow=True)
    d.box(796, Y, 150, 62, "mute", "stops the sound", kind="digital")
    for x, number, content in (
        (40, "1", "Take off a cable\nwith nothing at\nits other end."),
        (301, "2", "Let a resistor hold\nthe wire high when\nnobody sends."),
        (507, "3", "Take only whole\nlines and ignore\nthe rest."),
        (721, "4", "Show it: a light,\nthe screen or a\nline in the log."),
    ):
        d.text(x, Y + 66, number, size=20, bold=True)
        d.text(x + 20, Y + 66, content, size=15)
    d.text(24, 340, "In my box: the resistor inside the ESP32, the whole lines and the log.\n"
           "The 10 kΩ is for a serial cable that leaves the board. Connect it with the power off.", color=SOFT)
    return d
