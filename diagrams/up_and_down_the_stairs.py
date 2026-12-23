"""Steady voltage along the DubVoxBox analog board, from the circuit and the DC voltages in its docs/analog/README.md."""

import math

from sketch import RULE, SOFT, Drawing

UP, DOWN = 140, 340


def wave(d, x, y, width=64):
    d.wire(*[(x - width / 2 + i, round(y - 13 * math.sin(4 * math.pi * i / width), 1)) for i in range(width + 1)],
           kind="analog")


def stairs(d, x, value, down=False, right=True):
    """A capacitor in a vertical wire between the two floors."""
    middle = (UP + DOWN) / 2
    d.capacitor((x, middle - 5), (x, middle + 5))
    for start, end in ((UP, middle - 5), (middle + 5, DOWN)):
        d.wire((x, start), (x, end), kind="analog")
    side = 1 if right else -1
    d.text(x + side * 20, middle + 5, value, anchor="start" if right else "end")
    tip = middle + 62 if down else middle - 50
    d.wire((x, tip - 12 if down else tip + 12), (x, tip), kind="analog", arrow=True)


def draw():
    d = Drawing(
        940, 450,
        "A capacitor at every change of floor",
        "The steady voltage under the voice, drawn as two floors: 4.9 V upstairs and 0 V downstairs. The voice comes "
        "in at the input jack at 0 V, goes up through 100 nF to GAIN at 4.9 V and stays there to SUM, with no "
        "capacitor between them. It goes down through 10 uF to the VOLUME knob at 0 V, up through 1 uF to OUTPUT at "
        "4.9 V and down through 10 uF to the output jack at 0 V. The way to the codec goes down through 1 uF, and the "
        "way back goes up through 1 uF to SUM. 4.9 V was measured. 0 V comes from the circuit and was not "
        "checked at the codec's output. Resistors are left out, also the 12 k and 15 k that protect the codec.",
    )
    for y, name in ((UP, "4.9 V"), (DOWN, "0 V")):
        d.parts.append(f'<path d="M80,{y}H920" stroke="{RULE}" stroke-width="10"/>')
        d.text(24, y + 5, name, size=15, bold=True)
    d.wire((95, DOWN), (185, DOWN), kind="analog")
    d.wire((185, UP), (530, UP), kind="analog")
    d.wire((530, DOWN), (690, DOWN), kind="analog")
    d.wire((690, UP), (820, UP), kind="analog")
    d.wire((820, DOWN), (905, DOWN), kind="analog", arrow=True)
    stairs(d, 185, "100 nF")
    stairs(d, 310, "1 µF", down=True, right=False)
    stairs(d, 435, "1 µF")
    stairs(d, 530, "10 µF", down=True)
    stairs(d, 690, "1 µF")
    stairs(d, 820, "10 µF", down=True)
    for x in (310, 435):
        d.dot(x, UP, kind="analog")
    d.box(372, DOWN + 6, 158, 54, "Codec, ESP32", "echo and reverb", kind="digital")
    for x, y, name in ((130, DOWN, "input jack"), (245, UP, "GAIN"), (482, UP, "SUM"), (610, DOWN, "VOLUME knob"),
                       (755, UP, "OUTPUT"), (862, DOWN, "output jack")):
        wave(d, x, y - 34)
        d.text(x, y + 28 if y == DOWN else y - 60, name, anchor="middle", bold=True)
    d.text(24, 412, "4.9 V: measured. 0 V: from the circuit, but not checked at the codec's output. Resistors are left out, also the "
        "12 k and\n15 k that protect the codec. The small waves show where the voice is, not how big it is.", color=SOFT)
    return d
