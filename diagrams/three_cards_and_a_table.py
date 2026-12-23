"""Three cards, one always on the table: the PanelInbox of DubVoxBox. From lib/fx_core/src/controls/panel_inbox.cpp."""

from sketch import FILLS, INK, KINDS, PAPER, SOFT, TINTS, Drawing

# Title, what lies on the three places (card, set, mark), the swap, the text below.
STEPS = (
    ("1. The knob core writes a card", (("A", "set 5", "writing"), ("B", "set 3", "old"), ("C", "set 4", "playing")), "",
     "Set 5 goes on card A.\nNobody else can see it yet."),
    ("2. It swaps", (("B", "set 3", "free again"), ("A", "set 5", "NEW"), ("C", "set 4", "playing")), "left",
     "One step: card A goes to the\ntable, and B comes back."),
    ("3. If set 6 comes before the sound looks", (("A", "set 5", "never played"), ("B", "set 6", "NEW"), ("C", "set 4", "playing")), "left",
     "Nobody has taken set 5 yet.\nSet 6 takes its place."),
    ("4. The next block starts", (("A", "set 5", "free again"), ("C", "set 4", "old"), ("B", "set 6", "playing")), "right",
     "The audio core sees NEW, swaps\nand plays the whole set 6."),
)


def card(d, x, y, name, content, mark, blue):
    kind = "analog" if blue else "digital"
    color, _ = KINDS[kind]
    d.parts.append(
        f'<rect x="{x - 48}" y="{y}" width="96" height="78" rx="6" fill="{FILLS[kind] if blue else TINTS[kind]}" '
        f'stroke="{color}" stroke-width="2"/>'
    )
    d.text(x, y + 22, f"card {name}", anchor="middle", color=INK if blue else SOFT)
    d.text(x, y + 47, content, size=16, anchor="middle", bold=True)
    d.text(x, y + 68, mark, anchor="middle", bold=mark == "NEW")


def swap(d, x1, x2, y):
    d.wire((x1, y), (x2, y), arrow=True)
    d.wire((x2, y + 10), (x1, y + 10), arrow=True)


def draw():
    d = Drawing(
        900, 574, "Three cards: how the knobs get to the sound",
        "Four steps with three cards, A, B and C. The knob core holds one, the audio core holds one, and one lies on the table between "
        "them. 1: the knob core writes set 5 on its card A, which nobody else can see yet. 2: it swaps A with card B on the "
        "table and marks it NEW. 3: set 6 is ready before the audio core has looked, so the knob core writes it on card B and "
        "swaps again. Set 5 comes back and is never played. This is rare in DubVoxBox. 4: at the start of the next block the audio core sees "
        "NEW and swaps its card C for card B. It plays the whole set 6. If nothing is new, it keeps its card and plays the same set again. "
        "The blue card is the one that the audio core holds.",
    )
    for number, (title, places, swapped, note) in enumerate(STEPS):
        left, top = 24 + (number % 2) * 436, 62 + (number // 2) * 226
        d.parts.append(f'<rect x="{left}" y="{top}" width="416" height="212" rx="9" fill="{PAPER}" stroke="{KINDS["digital"][0]}"/>')
        d.text(left + 16, top + 27, title, size=16, bold=True)
        xs = (left + 72, left + 208, left + 344)
        for x, label in zip(xs, ("knob core", "table", "audio core")):
            d.text(x, top + 56, label, anchor="middle", color=SOFT)
        for place, (x, item) in enumerate(zip(xs, places)):
            card(d, x, top + 66, *item, blue=place == 2)
        if swapped:
            a, b = (xs[0], xs[1]) if swapped == "left" else (xs[1], xs[2])
            swap(d, a + 52, b - 52, top + 100)
        d.text(left + 16, top + 180, note, size=15)
    d.text(24, 530, "Nothing new? The audio core keeps its card and plays the same set again. It never waits.", size=15)
    d.text(24, 555, "An example. In my box step 3 is rare: a new set comes every 10 ms, a block every 1.45 ms.", color=SOFT)
    return d
