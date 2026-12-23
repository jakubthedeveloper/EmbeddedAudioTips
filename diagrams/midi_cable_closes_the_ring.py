"""The ground ring that a MIDI cable would close, and the gap that an optocoupler leaves.

The rule about pin 2 is from the MIDI electrical specification CA-033.
"""

from sketch import GLOW, SOFT, Drawing

TOP, BOTTOM = 160, 365


def draw():
    d = Drawing(
        900, 470,
        "What the MIDI cable does to the grounds",
        "A keyboard and a sampler, both connected to the same mixer with audio cables, drawn twice. Only the ground "
        "wires are drawn. On the left the MIDI input has no optocoupler and needs the ground wire of the MIDI cable, "
        "so keyboard, sampler and mixer make a closed ring where current can flow. On the right the MIDI input has "
        "an optocoupler. The ground wire of the MIDI cable ends at pin 2 of the sampler's socket, connected to nothing, "
        "light carries the notes, and the ring is open. The audio cables still join both grounds at the mixer, once.",
    )
    _panel(d, 24, "MIDI IN without an optocoupler", isolated=False)
    _panel(d, 474, "MIDI IN with an optocoupler", isolated=True)
    d.wire((450, 66), (450, 415))
    d.text(450, 448, "Only the ground wires are drawn. The keyboard and the sampler play through the same mixer.",
           anchor="middle", color=SOFT)
    return d


def _panel(d, x, title, isolated):
    left, right, middle = x + 60, x + 342, x + 201
    d.text(x, 72, title, size=16, bold=True)
    ring = ((left, TOP), (right, TOP), (right, BOTTOM), (left, BOTTOM), (left, TOP - 8))
    if not isolated:
        path = " ".join(f"{a:g},{b:g}" for a, b in ring)
        d.parts.append(f'<polyline points="{path}" fill="none" stroke="{GLOW}" stroke-width="16" stroke-linejoin="round"/>')
    d.wire((left, TOP), (left, BOTTOM), (right, BOTTOM), (right, TOP))
    if isolated:
        d.wire((left, TOP), (right - 55, TOP))
        d.text(middle, 210, "ends at pin 2 of the socket,\nconnected to nothing", anchor="middle")
        d.text(middle, 262, "Only light goes across.\nThe ring is open.", size=15, anchor="middle", bold=True)
    else:
        d.wire((left, TOP), (right, TOP))
        d.text(middle, 265, "Current can go\nround and round.", size=15, anchor="middle", bold=True)
    d.text(middle, TOP - 18, "MIDI cable", anchor="middle")
    d.box(left, TOP, 110, 60, "Keyboard")
    d.box(right, TOP, 110, 60, "Sampler")
    if isolated:
        d.terminal(right - 55, TOP, "")
    d.box(middle, BOTTOM, 110, 60, "Mixer")
    d.text(left + 14, 312, "audio cable")
    d.text(right - 14, 312, "audio cable", anchor="end")
