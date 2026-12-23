"""Three ways to hand over the knobs while the other core is writing. An illustration of the choice in tasks/T11b-panel-inbox.md."""

from sketch import FILLS, INK, KINDS, SOFT, TINTS, Drawing

KNOBS = ("SEND", "TIME", "FEEDBACK", "LEVEL")
ROWS = (
    ("One shared set", "new new old old", "The audio core reads in the middle\nof the writing: half new, half old."),
    ("One set with a lock", "", "The audio core waits at the door\nuntil the writing is done."),
    ("Three cards (mine)", "old old old old", "The audio core takes the last\nfinished set at once."),
)


def cells(d, x, y, states):
    for number, (knob, state) in enumerate(zip(KNOBS, states)):
        kind = "analog" if state == "new" else "digital"
        d.parts.append(
            f'<rect x="{x + number * 92}" y="{y}" width="88" height="48" rx="5" '
            f'fill="{FILLS[kind] if state == "new" else TINTS[kind]}" stroke="{KINDS[kind][0]}" stroke-width="2"/>'
        )
        d.text(x + number * 92 + 44, y + 20, knob, anchor="middle", color=INK)
        d.text(x + number * 92 + 44, y + 38, state, anchor="middle", color=SOFT if state == "old" else INK)


def draw():
    d = Drawing(
        900, 430, "A block starts while the knobs are being written",
        "Three ways to hand over the knobs, at a moment when the knob core has written the new SEND and TIME, but not FEEDBACK and LEVEL. "
        "With one shared set the audio core gets half of the new set and half of the old one. With a lock it has to wait until "
        "the writing is done. With three cards, the way DubVoxBox does it, it gets the last finished set at once, "
        "all old, and the new one comes with a later block. An illustration with four knobs.",
    )
    d.text(24, 60, "The knob core has written SEND and TIME. FEEDBACK and LEVEL are still to come.", size=15)
    d.text(236, 96, "what the audio core gets", color=SOFT)
    for number, (name, states, note) in enumerate(ROWS):
        y = 112 + number * 92
        d.text(24, y + 30, name, size=16, bold=True)
        if states:
            cells(d, 236, y, states.split())
        else:
            d.parts.append(
                f'<rect x="236" y="{y}" width="364" height="48" rx="5" fill="none" stroke="{KINDS["power"][0]}" '
                f'stroke-width="2" stroke-dasharray="{KINDS["power"][1]}"/>'
            )
            d.text(418, y + 30, "nothing yet: it waits", size=16, anchor="middle", bold=True)
        d.text(624, y + 20, note)
    d.text(24, 402, "An illustration with four knobs. The new set comes complete with a later block.", color=SOFT)
    return d
