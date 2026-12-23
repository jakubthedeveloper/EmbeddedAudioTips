"""The RudeBox pad input, from the circuit in the RudeBox README (Pad input wiring)."""

from sketch import GLOW, INK, SOFT, Drawing

JOBS = (
    ("100 kΩ", "lets only a little current through"),
    ("10 kΩ", "makes the hit smaller, together with 1"),
    ("1 nF", "takes the shortest spikes"),
    ("Two Schottky diodes", "cut off what is still too much, up and down"),
    ("100 nF", "lets the hit through and blocks a steady voltage"),
)


def badge(d, x, y, number):
    d.parts.append(f'<circle cx="{x:g}" cy="{y:g}" r="13" fill="{GLOW}" stroke="{INK}" stroke-width="1.5"/>')
    d.text(x, y + 5.5, str(number), size=16, anchor="middle", bold=True)


def draw():
    d = Drawing(
        900, 500,
        "Five jobs between a drum pad and a line input",
        "The pad tip goes through 1, 100 kilohms, to the signal wire. From the signal wire three branches go to ground: "
        "2, 10 kilohms; 3, 1 nanofarad; 4, two Schottky diodes in opposite directions. The signal then goes through 5, "
        "100 nanofarads, to LINE IN of the audio board, right channel. The pad sleeve goes to ground, which is also the "
        "ground of the board. 1 lets only a little current "
        "through, 2 makes the hit smaller together with 1, 3 takes the shortest spikes, 4 cuts off what is still too "
        "much, 5 lets the hit through and blocks a steady voltage. Never connect a pad straight to LINE IN.",
    )
    rail, ground = 125, 245
    d.resistor((125, rail), (245, rail))
    d.capacitor((670, rail), (770, rail))
    for start, end in ((125, 163), (207, 715), (725, 770)):
        d.wire((start, rail), (end, rail), kind="analog")
    d.terminal(120, rail, "Pad tip", kind="analog")
    d.terminal(775, rail, "LINE IN, right", side="right", kind="analog")
    d.text(210, rail - 24, "100 kΩ", size=16, anchor="middle")
    badge(d, 162, rail - 30, 1)
    d.text(742, rail - 24, "100 nF", size=16, anchor="middle")
    badge(d, 694, rail - 30, 5)

    d.resistor((285, rail), (285, ground))
    d.capacitor((405, rail), (405, ground))
    d.diode((525, rail), (525, ground), schottky=True)
    d.diode((595, ground), (595, rail), schottky=True)
    middle = (rail + ground) / 2
    d.text(305, middle + 24, "10 kΩ", size=16)
    badge(d, 319, middle - 12, 2)
    d.text(429, middle + 24, "1 nF", size=16)
    badge(d, 443, middle - 12, 3)
    badge(d, 560, middle, 4)
    for x in (285, 405, 525, 595):
        d.dot(x, rail, kind="analog")

    d.terminal(120, ground, "Pad sleeve")
    d.wire((125, ground), (595, ground))
    for x in (285, 405, 525):
        d.dot(x, ground)
    d.ground(405, ground)
    d.text(430, ground + 24, "ground, also of the board", color=SOFT)

    for number, (part, job) in enumerate(JOBS, 1):
        y = 312 + (number - 1) * 32
        badge(d, 40, y - 5, number)
        d.text(66, y, part, size=16, bold=True)
        d.text(250, y, job, size=16)
    d.text(24, 480, "Never connect a pad straight to LINE IN. A hard hit can give more than the input can take.", size=15, bold=True)
    return d
