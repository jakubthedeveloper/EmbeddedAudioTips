"""What arrives from the card when a block is bad, with and without a checksum. An example, calculated.

A block of 512 bytes is 256 samples of 16 bits, 5.8 ms at 44,100. Row 2 flips one bit (value 16,384) in one sample. Row 3 is
what arrives, not what is played: Samplotron stops the voice as soon as a read fails (src/stream_manager.cpp, ready(), and src/audio.cpp),
while up to 16 KB of the buffer and, near the start, 16 KB of the sound kept in memory are not played yet. 32,768 / 88,200 = 0.37 s.
"""

from math import pi, sin

from sketch import INK, SOFT, Drawing

FS, BLOCK, BLOCKS, FLIP = 44100, 256, 4, 640
ROWS = (
    ("The file on the card", "", "analog"),
    ("Without a checksum", "One bit is wrong, and nobody\nnotices. You hear a click.", "analog"),
    ("With a checksum", "Still bad after three tries,\nso the block is refused.", "analog"),
)


def wave():
    return [round(11000 * sin(2 * pi * 220 * n / FS)) for n in range(BLOCK * BLOCKS)]


def draw():
    d = Drawing(
        900, 544,
        "What arrives from the card when a block is bad",
        "The same 23 milliseconds of a tone three times, cut into four blocks of 5.8 milliseconds. First, the file on the card, a smooth "
        "wave. Second, without a checksum: one bit in block 3 is wrong and nobody notices, so the wave has a tall spike, which you "
        "hear as a click. Third, with a checksum: block 3 is still bad after three tries, so it is refused, and block 4 is not read. My "
        "sampler then stops the sound at once, up to 0.4 seconds before the bad block, because it reads ahead. An example, calculated.",
    )
    good = wave()
    wrong = good[:]
    wrong[FLIP] ^= 16384
    for number, (name, note, kind) in enumerate(ROWS):
        top = 76 + number * 136
        d.text(24, top + 44, name, size=15, bold=True)
        d.text(24, top + 66, note, color=SOFT)
        c = d.chart(270, top, 870, top + 104, (0, BLOCK * BLOCKS), (-18000, 30000))
        for block in range(BLOCKS + 1):
            x = c.x(block * BLOCK)
            d.parts.append(f'<path d="M{x:g},{top}V{top + 104}" stroke="{SOFT}" stroke-width="1" stroke-dasharray="4 5"/>')
        values = (good, wrong, good[: 2 * BLOCK])[number]
        c.curve(list(enumerate(values))[:: 1 if number == 1 else 4], kind=kind)
        if number == 2:
            d.text(c.x(2.5 * BLOCK), top + 62, "refused", size=15, anchor="middle", bold=True)
            d.text(c.x(3.5 * BLOCK), top + 62, "not read", size=15, anchor="middle", color=SOFT)
        if number == 1:
            d.text(c.x(FLIP) + 8, top + 16, "wrong", size=15, bold=True)
    for block in range(BLOCKS):
        d.text(270 + (block + 0.5) * 150, 474, f"block {block + 1}", anchor="middle", color=INK)
    d.text(24, 506, "My sampler then stops the sound at once, up to 0.4 s before the bad block, because it reads ahead.", color=INK)
    d.text(24, 528, "An example, calculated. One block is 512 bytes, 5.8 ms of mono sound with 16 bits at 44,100 samples a second.", color=SOFT)
    return d
