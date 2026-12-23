"""Two sizes of the AI team of DubVoxBox: the full team and the lighter one. No task went through both.

Full: .claude/skills/fx-task/SKILL.md at commit 5e532df. Light: the briefs of D06, D09 and D10.
"""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 610,
        "Two sizes of team",
        "The full team, by its first rules: a written task, then an AI that writes the code, then an AI that runs the tests, then four "
        "reviewers who each read the change: one compares it with the task, one with the coding rules, one checks the sound math, if the sound "
        "changes, and one checks how it fits the whole project. Mistakes go back to the writer and everybody reads again, up to three rounds. "
        "At the end comes the test on the box, if the task needs one. The lighter team, used for three tasks on the device: a written task, one writer, only the tests "
        "of the changed part, one reviewer who knows the whole project, and a short test on the box. Mistakes go back to the writer here too.",
    )
    d.text(24, 72, "The full team, by its first rules", size=16, bold=True)
    y = 200
    d.box(95, y, 140, 70, "task", "in writing", kind="digital")
    d.wire((165, y), (199, y), arrow=True)
    d.box(270, y, 140, 70, "writer", "tests and code", kind="digital")
    d.wire((340, y), (374, y), arrow=True)
    d.box(440, y, 130, 70, "test runner", "all tests", kind="digital")
    rows = (
        (100, "against the task"),
        (167, "against the coding rules"),
        (234, "sound math, if it changes"),
        (301, "fit with the whole project"),
    )
    d.wire((505, y), (525, y))
    d.wire((525, rows[0][0]), (525, rows[-1][0]))
    d.wire((725, rows[0][0]), (725, rows[-1][0]))
    for ry, note in rows:
        d.wire((525, ry), (539, ry), arrow=True)
        d.box(625, ry, 172, 54, "reviewer", note, kind="digital")
        d.wire((711, ry), (725, ry))
    d.wire((725, y), (759, y), arrow=True)
    d.box(820, y, 120, 70, "the box", "if needed", kind="analog")
    d.wire((625, 328), (625, 352), (270, 352), (270, 237), kind="digital", arrow=True)
    d.text(285, 374, "mistakes go back, everybody reads again, up to three rounds", color=SOFT)

    d.wire((24, 405), (876, 405), kind="digital")
    d.text(24, 440, "The lighter team, for three tasks on the device", size=16, bold=True)
    y = 505
    d.box(95, y, 140, 70, "task", "in writing", kind="digital")
    d.wire((165, y), (199, y), arrow=True)
    d.box(270, y, 140, 70, "writer", "tests and code", kind="digital")
    d.wire((340, y), (374, y), arrow=True)
    d.box(440, y, 130, 70, "tests", "of this part", kind="digital")
    d.wire((505, y), (529, y), arrow=True)
    d.box(625, y, 188, 70, "one reviewer", "fit with the whole project", kind="digital")
    d.wire((719, y), (759, y), arrow=True)
    d.box(820, y, 120, 70, "the box", "short test", kind="analog")
    d.text(24, 572, "Mistakes go back to the writer here too.\nGray: AI on the computer. Blue: the real device, with tests by AI, by hand and by ear.", color=SOFT)
    return d
