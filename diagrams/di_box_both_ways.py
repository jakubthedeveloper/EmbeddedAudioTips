"""A passive DI box in its normal direction and backwards. Levels from docs/analog of DubVoxBox, for a typical 1:10 box."""

from sketch import KINDS, PANEL, SOFT, Drawing



def draw():
    d = Drawing(
        900, 510,
        "The same DI box, forwards and backwards",
        "A passive DI box holds a transformer: two coils on one iron core, the jack side with ten times "
        "more turns than the XLR side. Forwards, a guitar goes into the jack and comes out of the XLR ten "
        "times smaller, for example 1 volt becomes 0.1 volt, for the microphone input of a mixer. Backwards, "
        "a microphone goes into the XLR and comes out of the jack ten times bigger, 0.04 volt from a loud voice close to an SM58 "
        "becomes 0.4 volt, for the input of my box. Calculated for a typical 1:10 box without load. An active DI box works only forwards.",
    )
    _row(d, 150, "Forwards: smaller", "Guitar", "for example 1 V", "Mixer", "mic input", "0.1 V", jack_first=True)
    _row(d, 355, "Backwards: bigger", "Microphone", "about 0.04 V", "My box", "GAIN input", "0.4 V", jack_first=False)
    d.parts.append(f'<path d="M24,252H876" stroke="{SOFT}" stroke-width="1"/>')
    d.text(
        24, 474,
        "Calculated for a typical 1:10 box, without load. 1 V is only an example. 0.04 V is a loud voice close to an SM58.\n"
        "The turns show the ratio, real coils have many more. An active DI box works only forwards.",
        color=SOFT,
    )
    return d


def _row(d, y, title, source, source_note, target, target_note, result, jack_first):
    d.text(24, y - 72, title, size=16, bold=True)
    d.box(90, y, 132, 60, source, source_note)
    d.box(805, y, 142, 60, target, target_note)
    d.parts.append(
        f'<rect x="265" y="{y - 78}" width="330" height="156" rx="10" fill="{PANEL}" '
        f'stroke="{SOFT}" stroke-width="2" stroke-dasharray="6 5"/>'
    )
    d.text(430, y - 86, "passive DI box", anchor="middle", color=SOFT)
    names = ("jack", "XLR") if jack_first else ("XLR", "jack")
    turns = (10, 1) if jack_first else (1, 10)
    _coil(d, 400, y, turns[0], side=-1)
    _coil(d, 460, y, turns[1], side=1)
    for x in (426, 434):
        d.wire((x, y - 56), (x, y + 56))
    d.text(338, y + 5, _turns(turns[0]), anchor="middle")
    d.text(522, y + 5, _turns(turns[1]), anchor="middle")
    d.wire((156, y), (259, y), kind="analog", arrow=True)
    d.wire((601, y), (734, y), kind="analog", arrow=True)
    d.text(208, y - 12, names[0], anchor="middle", bold=True)
    d.text(666, y - 12, names[1], anchor="middle", bold=True)
    d.text(666, y + 26, result, size=16, anchor="middle", bold=True)


def _turns(count):
    return "10 turns" if count == 10 else "1 turn"


def _coil(d, x, y, turns, side):
    """A coil as a row of half circles that bulge away from the core."""
    top = y - turns * 5
    sweep = 1 if side > 0 else 0
    arcs = "".join(f"a7,5 0 0 {sweep} 0,10" for _ in range(turns))
    d.parts.append(f'<path d="M{x},{y - 56}V{top}{arcs}V{y + 56}" fill="none" stroke="{KINDS["analog"][0]}" stroke-width="2.5"/>')
