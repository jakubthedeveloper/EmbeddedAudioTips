"""The way from a question to an answer, for a person or an AI assistant.

After the rules in DubVoxBox .claude/agents/fx-architect.md: read the facts first, take memory as a lead and not as an
answer, add a verified fact as one line with its source, and say "unverified" when it is not checked.
"""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 400,
        "From a question to an answer",
        "A question about the hardware goes first to the file of facts. If the line is there and fits the case, the answer comes "
        "with its source. If it isn't there, the way goes down to the source: a datasheet, the code or a measurement. What the "
        "AI remembers only says where to look. What was found goes back up to the file as a new line, and then into the answer. If "
        "nothing was found, the answer says: not verified.",
    )
    d.box(140, 120, 220, 70, "The question", "about the hardware")
    d.box(450, 120, 220, 70, "The file of facts", "is it there, and does it fit?", kind="analog")
    d.box(760, 120, 220, 70, "The answer", "with its source")
    d.wire((252, 120), (336, 120), arrow=True)
    d.wire((562, 120), (646, 120), arrow=True)
    d.text(604, 106, "yes", size=15, anchor="middle", bold=True)
    d.box(140, 290, 220, 70, "What AI remembers", "a hint where to look", kind="digital")
    d.box(450, 290, 220, 70, "The source", "datasheet, code, measurement", kind="analog")
    d.box(760, 290, 220, 70, "The answer", "\"not verified\"", kind="power")
    d.wire((252, 290), (336, 290), kind="digital", arrow=True)
    d.wire((562, 290), (646, 290), arrow=True)
    d.text(604, 276, "nothing", size=15, anchor="middle", bold=True)
    d.wire((410, 157), (410, 251), arrow=True)
    d.text(398, 210, "no", size=15, anchor="end", bold=True)
    d.wire((490, 253), (490, 159), arrow=True)
    d.text(504, 210, "found: a new line", size=15, bold=True)
    d.text(24, 378, "Simplified from the rules for the AI assistant in DubVoxBox. They work for people too.", color=SOFT)
    return d
