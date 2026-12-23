"""What to do with the process when a fault slips through. General advice, not a rule from DubVoxBox."""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 480,
        "A fault got through. Which step to add? (general advice)",
        "Start from the fault and ask who could have found it. If a computer can check it, add a test. If somebody "
        "could see it by reading, add that one point to the reviewer's list. If it shows only on the device or by ear, add "
        "it to the short test on the box. Later look back at the reviewer's point and the box check: if one has found nothing useful for a long time, "
        "keep it only for risky changes. Tests stay, and so do checks that protect ears and speakers. General advice.",
    )
    d.box(450, 90, 330, 56, "a fault got through", "who could have found it?", kind="plain")
    d.wire((450, 118), (450, 150))
    d.wire((155, 150), (745, 150))
    columns = (
        (155, "a computer", "it is a number or\na yes or no", "add a test", "it runs every time", "digital"),
        (450, "a reader", "it shows in\nthe code or the plan", "add one point", "to the reviewer's list", "digital"),
        (745, "only the device", "power, wires, time,\nor how it sounds", "add it to the box test", "short, the same each time", "analog"),
    )
    for x, who, why, step, note, kind in columns:
        d.wire((x, 150), (x, 176), arrow=True)
        d.box(x, 219, 220, 84, who, why, kind="plain")
        d.wire((x, 262), (x, 294), arrow=True)
        d.box(x, 326, 220, 62, step, note, kind=kind)
        if kind == "analog" or x == 450:
            d.wire((x, 358), (x, 378))
    d.wire((450, 378), (745, 378))
    d.wire((597, 378), (597, 398), arrow=True)
    d.text(597, 420, "Later: has this step found anything useful?", size=15, anchor="middle", bold=True)
    d.text(597, 441, "If not for a long time, keep it only for risky changes.\nTests stay, and so do checks that protect ears and speakers.", anchor="middle", color=SOFT)
    return d
