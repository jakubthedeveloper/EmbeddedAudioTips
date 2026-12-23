"""When a block of sound is made and when it is played. Calculated, drawn to scale.

The third strip is a general example with one spare block, not the buffer of the box.

The shares are from DubVoxBox: 65 % and 135 % from docs/device/stage-2.md (the case "typical", 135 is the
average of the stock build), 92 % and 129 % from tasks/D09-steady-cpu-load.md.
"""

from sketch import FILLS, INK, KINDS, ON_FILL, SOFT, Drawing

LEFT, SLOT, SLOTS, HEIGHT = 112, 84, 9, 30


def finish_times(costs):
    """A block starts when its input is there, one per slot, and when the block before it is done."""
    spans, free = [], 0.0
    for number, cost in enumerate(costs):
        start = max(number, free)
        free = start + cost
        spans.append((start, free))
    return spans


def play_slots(spans, first_slot):
    """The next finished block in every slot, or None when it is not ready."""
    slots, waiting = [], 0
    for slot in range(first_slot, SLOTS):
        ready = waiting < len(spans) and spans[waiting][1] <= slot
        slots.append((slot, waiting + 1 if ready else None))
        waiting += ready
    return slots


def bar(d, start, end, top, label, kind):
    x, width = LEFT + start * SLOT, (min(end, SLOTS) - start) * SLOT
    if end > SLOTS:  # goes on after the drawing, so its right side stays open
        shape = f"M{x + width:g},{top}H{x + 5:g}q-4,0 -4,4v{HEIGHT - 8}q0,4 4,4H{x + width:g}"
        d.parts.append(f'<path d="{shape}" fill="{FILLS[kind]}" stroke="{KINDS[kind][0]}" stroke-width="1.5"/>')
        d.text(x + width / 2, top + 20, f"{label} ...", anchor="middle", bold=True, color=ON_FILL[kind])
        return
    d.parts.append(
        f'<rect x="{x + 1:g}" y="{top}" width="{width - 2:g}" height="{HEIGHT}" rx="4" '
        f'fill="{FILLS[kind]}" stroke="{KINDS[kind][0]}" stroke-width="1.5"/>'
    )
    d.text(x + width / 2, top + 20, label, anchor="middle", bold=True, color=ON_FILL[kind])


def strip(d, top, title, costs, first_slot, waits=False):
    d.text(24, top, title, size=15, bold=True)
    made, played = top + 16, top + 16 + HEIGHT + 10
    for slot in range(SLOTS + 1):
        x = LEFT + slot * SLOT
        d.parts.append(f'<path d="M{x},{made - 4}V{played + HEIGHT + 4}" stroke="{SOFT}" stroke-width="1"/>')
    d.text(24, made + 20, "made")
    d.text(24, played + 20, "played")
    spans = finish_times(costs)
    for number, (start, end) in enumerate(spans, 1):
        if start < SLOTS - 0.05:
            late = end - start > 1
            bar(d, start, end, made, str(number) if end - start > 0.2 else "", "digital" if not late else "power")
    if waits:
        d.text(LEFT + 1.5 * SLOT, played + 20, "1 waits", anchor="middle", color=SOFT)
    for slot, number in play_slots(spans, first_slot):
        if number:
            bar(d, slot, slot + 1, played, str(number), "analog")
        else:
            d.text(LEFT + (slot + 0.5) * SLOT, played + 20, "silence", anchor="middle", bold=True)


def draw():
    d = Drawing(
        900, 520,
        "The next block has to be ready before this one ends",
        "Three time strips. Each column is 1.45 milliseconds, the length of one block of 64 samples. "
        "First: every block takes 65 percent of a column to make, so it is ready when its turn to play comes. "
        "Second: every block takes 135 percent. It starts with silence, plays blocks 1 and 2, then silence, then "
        "3, 4 and 5, then silence again. In the long run about a quarter of the sound is missing. Third, an example "
        "with one spare block: block 3 takes 129 percent, the others 92, and block 1 waits for one column before it "
        "plays. The spare block covers the late one and there is no gap. Calculated examples, for a program that plays silence when a block is late.",
    )
    d.text(24, 58, "One column is 1.45 ms, the length of one block (64 samples at 44,100 a second)", color=SOFT)
    strip(d, 100, "Every block takes 65 % of its time: no gaps", [0.65] * 9, 1)
    strip(d, 230, "Every block takes 135 %: in the long run, about a quarter of the sound is missing", [1.3475] * 9, 1)
    strip(d, 360, "An example with one spare block. Block 3 takes 129 %, the others 92 %: no gaps",
          [0.92, 0.92, 1.29] + [0.92] * 6, 2, waits=True)
    d.text(24, 480, "Dark blocks take longer to make than they last.", color=INK)
    d.text(24, 502, "Calculated examples, for a program that plays silence when the next block is not ready.", color=SOFT)
    return d
