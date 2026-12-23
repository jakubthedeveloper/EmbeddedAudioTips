"""Where an echo and a reverb read and write their memory, both strips to one scale.

The lengths are the ones in DubVoxBox: lib/fx_core/src/fx_config.h (the plate and TIME).
"""

from sketch import FILLS, KINDS, SILVER, SOFT, Drawing

LEFT, RIGHT = 40, 860
GAP = 4  # pixels between the strips of the reverb
ECHO_FRAMES = 66150  # 1.5 s at 44,100 Hz
ECHO_READ = 33075  # an example: TIME at 750 ms
# Each delay line of the reverb in the order of its memory: length, then every place it is read.
REVERB = (
    (210, (210,)),
    (159, (159,)),
    (562, (562,)),
    (410, (410,)),
    (996, (996,)),
    (6598, (6598, 2949, 523, 5375)),
    (2667, (2667, 277, 1820)),
    (5512, (5512, 1580, 3961)),
    (1345, (1345,)),
    (6249, (6249, 394, 4407, 3128)),
    (3936, (3936, 2835, 496)),
    (4687, (4687, 2958, 179)),
)


def px(frames):
    return LEFT + frames / ECHO_FRAMES * (RIGHT - LEFT)


def strip(d, x1, x2, y, height=44):
    d.parts.append(
        f'<rect x="{x1:.1f}" y="{y}" width="{x2 - x1:.1f}" height="{height}" fill="{SILVER}" '
        f'stroke="{KINDS["digital"][0]}" stroke-width="1.5"/>'
    )


def read_mark(d, x, y):
    """A pointer that comes from above and touches the strip at y."""
    d.parts.append(
        f'<path d="M{x:.1f},{y}L{x - 5:.1f},{y - 15}H{x + 5:.1f}Z" fill="{FILLS["analog"]}" '
        f'stroke="{KINDS["analog"][0]}" stroke-width="1.2"/>'
    )


def write_mark(d, x, y):
    """A pointer that comes from below and touches the strip at y."""
    d.parts.append(f'<path d="M{x:.1f},{y}L{x - 5:.1f},{y + 15}H{x + 5:.1f}Z" fill="{FILLS["power"]}"/>')


def draw():
    places = sum(len(reads) for _, reads in REVERB)
    assert (len(REVERB), places) == (12, 26)
    d = Drawing(
        900, 490,
        "An echo reads in one place, a reverb in many",
        "Two strips of memory drawn to the same scale. The echo of up to 1.5 seconds is one long strip with one "
        "place where the sound is written and one where it is read, here 750 milliseconds later. The reverb is "
        "twelve short strips, 0.76 seconds together, with twelve writing places and 26 reading places. For every "
        "sample, all of them are used once. Further to the right is older sound. The echo has a second strip like "
        "this for the tape positions, not drawn. From the lengths in my program.",
    )
    d.text(24, 58, "The memory of both effects to the same scale, from the lengths in my program", color=SOFT)
    read_mark(d, 34, 92)
    d.text(48, 89, "read for every sample")
    write_mark(d, 244, 77)
    d.text(258, 89, "written for every sample")

    top = 168
    d.text(LEFT, 132, "Echo: one long strip, 1.5 seconds", size=15, bold=True)
    strip(d, LEFT, RIGHT, top)
    read_mark(d, px(ECHO_READ), top)
    write_mark(d, LEFT, top + 44)
    d.text(px(ECHO_READ) + 14, top - 8, "TIME moves this place, here 750 ms back")
    d.text(LEFT + 14, top + 60, "the voice goes in here")
    d.text(
        LEFT, top + 82, "My echo has a second strip like this for the tape positions, not drawn here.", color=SOFT
    )

    top = 340
    d.text(LEFT, 304, "Reverb: twelve short strips, 0.76 seconds together", size=15, bold=True)
    x, scale = LEFT, (RIGHT - LEFT) / ECHO_FRAMES
    for frames, reads in REVERB:
        strip(d, x, x + frames * scale, top)
        for read in reads:
            read_mark(d, x + read * scale, top)
        write_mark(d, x, top + 44)
        x += frames * scale + GAP
    d.text(x + 20, top + 8, "26 reading places", size=15, bold=True)
    d.text(x + 20, top + 30, "12 writing places", size=15, bold=True)
    d.text(x + 20, top + 52, "The longest strip is 150 ms.", color=SOFT)
    d.text(24, 428, "Further to the right is older sound.", bold=True)
    d.text(24, 449, "For every sample, 44,100 times a second, each place is used once and the sound moves on by one number.")
    d.text(24, 472, "The first four strips of the reverb are only 4 to 13 ms long.", color=SOFT)
    return d
