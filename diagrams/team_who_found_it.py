"""Eight real faults and decisions from DubVoxBox, sorted by the step that found them.

Sources: tasks T00, T03, T15a (reviews), D01, D09 and docs/device/stage-2.md (the box), T10 (ears).
"""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 520,
        "Who found it, or decided it?",
        "Examples from one echo box. Found by a reviewer, by reading, calculating and breaking the code on purpose: a wrong version of the ESP32 tools written into "
        "the task, a test that would miss a buzz, and a reverb too big for one piece of memory. Found on the real box: a "
        "program that stopped at the start, a hum at 689 hertz, and an echo that was often missing after power-on. Decided by "
        "listening: a finer way to read the echo that I couldn't hear, and which hum fix to keep, the one that best removed the most annoying tone.",
    )
    columns = (
        (155, "A reviewer", "reads, calculates,\nbreaks the code on purpose", "digital", (
            ("wrong version", "of the ESP32 tools,\nwritten into the task"),
            ("a blind test", "it would have\nmissed a buzz"),
            ("reverb too big", "for one piece\nof memory"),
        )),
        (450, "The real box", "I hear it,\nor a tool measures it", "analog", (
            ("stops at start", "the big memory\nwas not switched on"),
            ("hum at 689 Hz", "the processor\nsleeps and wakes"),
            ("no echo", "often, after\npower-on"),
        )),
        (745, "My ears decided", "by comparing versions", "analog", (
            ("no difference", "a finer way to read\nthe echo, not worth it"),
            ("which hum fix", "the one that best removed\nthe most annoying tone"),
        )),
    )
    for x, title, how, kind, items in columns:
        d.text(x, 82, title, size=18, anchor="middle", bold=True)
        d.text(x, 106, how, size=14, anchor="middle", color=SOFT)
        for number, (label, note) in enumerate(items):
            d.box(x, 190 + number * 105, 240, 84, label, note, kind=kind)
    d.text(24, 490, "Examples from my echo box, not a count of everything that was found.", color=SOFT)
    return d
