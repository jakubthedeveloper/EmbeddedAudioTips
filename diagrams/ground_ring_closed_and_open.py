"""The ring of ground between Samplotron and a mixer, closed and opened. From its docs/documentation.md."""

from sketch import GLOW, SOFT, Drawing

TOP, BOTTOM = 135, 375


def draw():
    d = Drawing(
        900, 470,
        "Two ground connections make a ring, one does not",
        "The sampler and the mixer twice. On the left their grounds are joined by the ground wire of "
        "the audio cable, and a second time through the power supply and a meeting point, which is one "
        "of these: the mains earth, a computer or a shared supply. Together this makes a closed ring. "
        "On the right an isolator sits between the power supply and the sampler. Its output and its "
        "input are drawn as two parts with a gap between them, so the ring is open.",
    )
    _panel(d, 24, "Joined twice", isolated=False)
    _panel(d, 474, "With an isolator", isolated=True)
    d.wire((450, 66), (450, 420))
    d.text(450, 452, "Only the ground side of the power wires is drawn.", anchor="middle", color=SOFT)
    return d


def _panel(d, x, title, isolated):
    left, right = x + 75, x + 325
    d.text(x, 72, title, size=16, bold=True)
    if not isolated:
        band(d, (left, TOP + 15), (right, TOP + 15), (right, BOTTOM), (left, BOTTOM), (left, TOP + 8))
    d.wire((left, TOP - 15), (right - 50, TOP - 15), kind="analog", arrow=True)
    d.text(x + 200, TOP - 24, "sound", anchor="middle")
    d.wire((left, TOP + 15), (right, TOP + 15))
    d.text(x + 200, TOP + 38, "ground wire of\nthe audio cable", anchor="middle")
    if isolated:
        d.wire((left, TOP), (left, 220))
        d.wire((left, 290), (left, BOTTOM), (right, BOTTOM), (right, TOP))
    else:
        d.wire((left, TOP), (left, BOTTOM), (right, BOTTOM), (right, TOP))
    d.box(left, TOP, 110, 64, "Sampler")
    d.box(right, TOP, 100, 64, "Mixer")
    d.box(left, BOTTOM, 110, 64, "Power", "supply")
    d.box(right - 15, BOTTOM + 8, 170, 98, "Meeting point", "one of these:\nmains earth, a computer,\na shared supply")
    if isolated:
        d.box(left, 215, 110, 36, "output", kind="digital")
        d.box(left, 293, 110, 36, "input", kind="digital")
        d.text(left + 68, 250, "Isolator: a gap,\nthe ring is open", size=15, bold=True)
    else:
        d.text(x + 200, 253, "current can go\nround and round", size=15, anchor="middle", bold=True)


def band(d, *points):
    """A wide pale line under the wires, to mark a closed path."""
    path = " ".join(f"{x:g},{y:g}" for x, y in points)
    d.parts.append(
        f'<polyline points="{path}" fill="none" stroke="{GLOW}" stroke-width="16" stroke-linejoin="round"/>'
    )
