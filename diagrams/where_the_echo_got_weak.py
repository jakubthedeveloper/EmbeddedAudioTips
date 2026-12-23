"""The five tests that led from the output back to the line input, in tip 14.

From "Codec path check" in DubVoxBox docs/analog/README.md.
"""

from sketch import KINDS, PAPER, RULE, SOFT, Drawing

STOPS = (
    (95, "direct voice", "a copy goes\nto the echo", "analog"),
    (270, "12k", "and 15k\nto ground", "analog"),
    (445, "LINE IN", "input of the\naudio board", "analog"),
    (620, "codec, ESP32", "make the echo", "digital"),
    (795, "mixing point", "echo joins\nthe voice", "analog"),
)
TESTS = (
    ("1", "Smaller resistor, 3.6k, at the mixing point", "echo loud enough, by ear", "hides the loss, adds noise"),
    ("2", "Program drives both output channels", "no change", "not a wrong channel"),
    ("3", "Listened before and after the 12k", "much weaker after it", "the loss is at the input"),
    ("4", "Ohmmeter from LINE IN to ground, power off", "14.69k", "15k is fine, capacitors don't show"),
    ("5", "ESP32 held in reset, listened at LINE IN", "just as weak", "not the program"),
)


def draw():
    d = Drawing(
        900, 470,
        "Five tests, from the output back to the input",
        "The path of the echo: direct voice, 12k resistor with 15k to ground, LINE IN, codec and ESP32, mixing "
        "point. Test 1: a smaller resistor, 3.6k, at the mixing point made the echo loud enough by ear, but it only "
        "hides the loss and adds noise. Test 2: driving both output channels changed nothing. Test 3: the signal "
        "was much weaker after the 12k than before it, so the loss is at the input. Test 4: with the power off, an ohmmeter "
        "showed 14.69k from LINE IN to ground, so the 15k resistor is fine, but capacitors don't show in this test. Test 5: with the ESP32 in reset the signal at LINE IN was just as weak.",
    )
    y = 125
    for (x, name, note, kind), after in zip(STOPS, STOPS[1:] + (None,)):
        d.box(x, y, 132, 74, name, note, kind=kind)
        if after:
            d.wire((x + 66, y), (after[0] - 67, y), kind="analog", arrow=True)
    for number, x in (("3", 357), ("4", 445), ("5", 480), ("2", 707), ("1", 795)):
        _badge(d, x, 62 if number != "3" and number != "2" else 98, number)
    top = 215
    for x, head in ((60, "What I did"), (400, "What happened"), (640, "What it told me")):
        d.text(x, top, head, color=SOFT)
    for row, (number, did, result, meaning) in enumerate(TESTS):
        line = top + 38 + row * 44
        _badge(d, 36, line - 5, number)
        d.text(60, line, did)
        d.text(400, line, result, bold=True)
        d.text(640, line, meaning)
        d.parts.append(f'<path d="M24,{line + 17}H876" stroke="{RULE}" stroke-width="1"/>')
    return d


def _badge(d, x, y, number):
    d.parts.append(f'<circle cx="{x}" cy="{y}" r="12" fill="{KINDS["power"][0]}"/>')
    d.text(x, y + 5, number, anchor="middle", bold=True, color=PAPER)
