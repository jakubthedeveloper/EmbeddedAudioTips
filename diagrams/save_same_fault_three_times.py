"""An example of a failed save: the old text on the screen, a fault that hides from the log, and the new text.

Samplotron: docs/save-errors.md ("a failure that disappears with the serial monitor open"), src/display_ssd1309.cpp
("Save ERR" before 78188de, "SAVE E%02u" after it), src/sampler_save_service.cpp ("Save: configuration saved").
That document gives it as general advice, so the drawing is an example and not a record. E15 is the example used there.
"""

from sketch import INK, KINDS, PANEL, PAPER, RULE, SOFT, Drawing

ROWS = (
    ("No computer", "the old text", "Save ERR", "nobody can read it", "It failed, but where?"),
    ("Computer on USB", "monitor open, the fault hides", "Saved", "Save: configuration saved", "No fault, so nothing to find."),
    ("No computer", "the new text", "SAVE E15", "not needed", "Code 15: the card gave back\nsomething else."),
)


def screen(d, x, y, words):
    d.parts.append(f'<rect x="{x}" y="{y}" width="170" height="64" rx="6" fill="{INK}" stroke="{KINDS["digital"][0]}" stroke-width="3"/>')
    d.parts.append(
        f'<text x="{x + 85}" y="{y + 40}" font-size="22" font-weight="600" text-anchor="middle" fill="{PAPER}" '
        f'font-family="ui-monospace, Menlo, Consolas, monospace">{words}</text>'
    )


def draw():
    d = Drawing(
        900, 410,
        "A save fails. What can you read?",
        "An example in three rows, each with the screen of the sampler, the messages for a computer, and what you learn. One: no computer, the "
        "old text. The screen says Save ERR, nobody can read the messages, and you know that it failed, but not where. "
        "Two: a computer on USB with the serial monitor open, and the fault hides. The screen says Saved, the message is Save: configuration saved, "
        "and there is no fault to find. Three: no computer, the new text. The screen says SAVE E15, which means code 15: the card gave "
        "back something else than was written. No computer is needed. It is an example, not a record from my sampler.",
    )
    for x, head in ((250, "On its own screen"), (446, "Messages for a computer"), (660, "What you learn")):
        d.text(x, 72, head, size=15, bold=True)
    for number, (how, detail, words, log, learned) in enumerate(ROWS):
        y = 88 + number * 94
        new = number == 2
        d.parts.append(
            f'<rect x="24" y="{y}" width="852" height="84" rx="8" fill="{PANEL}" '
            f'stroke="{KINDS["analog"][0] if new else RULE}" stroke-width="{2.5 if new else 1.5}"/>'
        )
        d.text(40, y + 38, how, size=16, bold=True)
        d.text(40, y + 59, detail, color=SOFT)
        screen(d, 250, y + 10, words)
        d.text(446, y + 47, log, color=INK if number == 1 else SOFT)
        d.text(660, y + (38 if "\n" in learned else 47), learned, size=15)
    d.text(24, 394, "An example, not a record from my sampler. The number says at which step the save stopped, not why.", color=SOFT)
    return d
