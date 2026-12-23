"""The way from the car to the drum machine, and which parts of it were tested.

From the notes, the programs and one recording of the car tempo project, which is not public.
"""

from sketch import GLOW, INK, SOFT, Drawing


def draw():
    d = Drawing(
        900, 440,
        "From the engine to the drums",
        "The car gives its engine speed to an adapter in the diagnostic socket, and the adapter sends it over Bluetooth to an ESP32. "
        "In the ESP32 there are two jobs. Job 1 asks for the engine speed and waits for the answer. Job 2 sends 24 MIDI ticks "
        "for every beat to the drum machine. Job 1 gives job 2 only two things, the tempo and whether to play or stop. Tested in the car with a small test program: "
        "from the car to job 1, 27.8 answers a second, no errors. Tested with the drum machine: a simpler clock without the glide, with a new random tempo every 2 seconds. "
        "The whole way at once was only compiled and has not been tried in the car. Only with the car parked outdoors.",
    )
    y = 150
    d.parts.append(f'<rect x="378" y="76" width="332" height="146" rx="12" fill="{GLOW}" fill-opacity="0.4"/>')
    d.text(544, 98, "ESP32", size=16, anchor="middle", bold=True)
    d.box(72, y, 96, 66, "Car", "parked")
    d.box(232, y, 120, 66, "Adapter", "in the socket", kind="digital")
    d.box(454, y, 136, 66, "Job 1", "asks and waits", kind="digital")
    d.box(638, y, 134, 66, "Job 2", "sends MIDI ticks", kind="analog")
    d.box(810, y, 134, 66, "Drum machine", "follows")
    d.wire((121, y), (171, y), kind="digital", arrow=True)
    d.wire((293, y), (384, y), kind="digital", arrow=True)
    d.text(334, y - 14, "Bluetooth", anchor="middle", color=SOFT)
    d.wire((523, y), (570, y), kind="analog", arrow=True)
    d.text(544, y + 56, "the tempo, and play or stop", anchor="middle")
    d.wire((706, y), (742, y), kind="analog", arrow=True)
    _span(d, 24, 522, 262, "Tested in the car", "a small test program,\n27.8 answers a second, no errors", "digital")
    _span(d, 571, 878, 262, "Tested with the drum machine", "a simpler clock, with a new\nrandom tempo every 2 seconds", "analog")
    _span(d, 24, 878, 356, "The whole way at once", "only compiled, not yet tried in the car", "power")
    d.text(24, 424, "Only with the car parked outdoors, and never while driving.", size=15, bold=True)
    return d


def _span(d, left, right, y, title, note, kind):
    d.wire((left, y - 10), (left, y), (right, y), (right, y - 10), kind=kind)
    d.text((left + right) / 2, y + 22, title, size=15, anchor="middle", bold=True, color=INK)
    d.text((left + right) / 2, y + 42, note, anchor="middle", color=SOFT)
