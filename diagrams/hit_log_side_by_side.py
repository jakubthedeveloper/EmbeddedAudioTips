"""What the RudeBox trigger log prints for four signals and what it means. Calculated with example waves."""

from how_loud_or_how_long import FOLLOW, first_window, hit, jump, lasts, measure, rect, spike
from sketch import FILLS, KINDS, PANEL, RULE, SOFT, Drawing

CASES = (
    ("A spike", spike(), "Refused, as it should be."),
    ("A jump", jump(), "Refused. The tail is under\n20% of the highest number."),
    ("A soft hit\nthat fades fast", hit(height=250, fade_ms=1.5), "Refused too. If you want it,\nsee the steps on the page."),
    ("A normal hit", hit(), "Accepted. If nobody hit the\npad, look for the cause."),
)


def draw():
    rows = []
    for name, wave, meaning in CASES:
        window = first_window(wave)[1]
        rows.append((name, wave, measure(window), lasts(window), meaning))
    spoken = " ".join(
        f"{name.replace(chr(10), ' ')}: triggerAccepted {int(ok)}, validationMax {m['highest']}, activeSamples {m['active']}, "
        f"tailMaximum {m['tail highest']}, tailActiveSamples {m['tail active']}. " + meaning.replace("\n", " ")
        for name, _, m, ok, meaning in rows
    )
    d = Drawing(
        900, 474, "Four signals in the log",
        "A table of what the program prints for four example signals. " + spoken
        + " A hit needs activeSamples 48 or more, tailActiveSamples 16 or more and a tailMaximum of at least 20 percent of validationMax."
        " Calculated for example waves, not recorded.",
    )
    columns = ((316, "trigger\nAccepted"), (398, "validation\nMax"), (482, "active\nSamples"), (562, "tail\nMaximum"), (645, "tailActive\nSamples"))
    for x, label in columns:
        d.text(x, 68, label, anchor="middle", color=SOFT)
    d.text(700, 86, "what it means", color=SOFT)
    for row, (name, wave, m, ok, meaning) in enumerate(rows):
        y = 104 + row * 76
        d.parts.append(f'<path d="M24,{y}H880" stroke="{RULE}" stroke-width="1.5"/>')
        d.text(24, y + (43 if "\n" not in name else 34), name, size=15, bold=True)
        c = d.chart(150, y + 8, 262, y + 68, (0, 160), (-1050, 1050))
        c.curve(list(enumerate(wave)))
        rect(d, 290, y + 20, 52, 36, FILLS["analog"] if ok else PANEL, KINDS["analog" if ok else "digital"][0], 7)
        failed = (False, False, m["active"] < 48, m["tail highest"] < 0.2 * m["highest"], m["tail active"] < 16)
        values = (int(ok), m["highest"], m["active"], m["tail highest"], m["tail active"])
        for (x, _), value, bad in zip(columns, values, failed):
            d.text(x, y + 43, str(value), size=16, anchor="middle", bold=bad)
        d.text(700, y + 34, meaning)
    d.parts.append(f'<path d="M24,408H880" stroke="{RULE}" stroke-width="1.5"/>')
    d.text(24, 432, f"Bold: the number that says no. Needed: activeSamples 48, tailActiveSamples 16 (numbers of {FOLLOW} or more),", color=SOFT)
    d.text(24, 451, "tailMaximum 20% of validationMax. Calculated for example waves, not recorded.", color=SOFT)
    return d
