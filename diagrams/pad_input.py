"""The RudeBox pad input, from the circuit in the RudeBox README."""

from sketch import Drawing


def draw():
    d = Drawing(
        860, 330,
        "From a drum pad to a line input",
        "The pad tip goes through 100k to the signal node. From that node 10k, 1 nF and "
        "two opposite Schottky diodes go to ground, and 100 nF leads to the codec line input.",
    )
    rail, ground = 110, 240
    d.terminal(110, rail, "Pad tip")
    d.resistor((115, rail), (255, rail), "100k")
    d.wire((255, rail), (640, rail))
    d.capacitor((640, rail), (730, rail), "100 nF")
    d.terminal(735, rail, "LINE IN", side="right")

    d.resistor((255, rail), (255, ground), "10k")
    d.capacitor((365, rail), (365, ground), "1 nF")
    d.diode((475, rail), (475, ground), schottky=True)
    d.diode((585, ground), (585, rail), schottky=True)
    for x in (255, 365, 475, 585):
        d.dot(x, rail)

    d.terminal(110, ground, "Pad sleeve")
    d.wire((115, ground), (585, ground))
    for x in (255, 365, 475):
        d.dot(x, ground)
    d.ground(365, ground)

    d.text(255, 300, "makes it smaller", size=14, anchor="middle")
    d.text(365, 300, "calms fast spikes", size=14, anchor="middle")
    d.text(530, 300, "Schottky clamps: cut off the rest", size=14, anchor="middle")
    d.text(685, 150, "lets the hit through,\nblocks steady voltage", size=14, anchor="middle")
    return d
