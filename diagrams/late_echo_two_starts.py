"""Why the same start code could give two different delays, and the start that gives one.

DubVoxBox: docs/platform/FACTS.md (the I2S rows of 2026-12-18), tasks/D04-audio-io-and-console.md (the log) and
AudioPort::drain() in lib/fx_device_drivers/src/audio_port.cpp. An illustration, not to scale: only the delays were
measured, not where in a block the two old builds started.
"""

from sketch import FILLS, GLOW, INK, KINDS, PANEL, RULE, SOFT, Drawing

FIRST, BLOCK, TICKS = 60, 160, 6


def panel(d, top, height):
    d.parts.append(f'<rect x="24" y="{top}" width="852" height="{height}" rx="8" fill="{PANEL}" stroke="{RULE}"/>')


def time_line(d, y, preparations_end):
    """Ticks where a new block is ready, the preparations, and the moments when they can be done."""
    for number in range(TICKS):
        x = FIRST + number * BLOCK
        if x < 860:
            d.wire((x, y - 56), (x, y), kind="digital")
    d.parts.append(
        f'<rect x="{FIRST - 16}" y="{y - 38}" width="{preparations_end - FIRST + 16}" height="30" rx="4" '
        f'fill="{FILLS["digital"]}" stroke="{KINDS["digital"][0]}" stroke-width="1.5"/>'
    )
    d.text((FIRST - 16 + preparations_end) / 2, y - 18, "preparations at power-on", anchor="middle")
    d.wire((44, y), (856, y), arrow=True)


def draw():
    d = Drawing(
        900, 520,
        "The program joins a line that is already moving",
        "Two time drawings, not to scale. Before: the sound starts as soon as the preparations at power-on are done, "
        "and that can be at any moment of a block. With the same start code the delay was 6.29 milliseconds in one build and "
        "7.74 in the next. After: when the preparations are done, at any moment, the program waits for a new block, "
        "then half a block more, fills the line with silence and starts there. Measured delay on three "
        "starts 7.75, 7.73 and 7.73 milliseconds, and with preparations half a block longer 7.73 and 7.73.",
    )
    panel(d, 54, 184)
    d.text(44, 82, "Before: the sound starts when the preparations are done", size=15, bold=True)
    y, done = 170, 260
    d.parts.append(f'<rect x="{done}" y="{y - 56}" width="{BLOCK}" height="56" fill="{GLOW}"/>')
    time_line(d, y, done)
    d.wire((done + BLOCK / 2, y + 28), (done + BLOCK / 2, y + 3), kind="analog", arrow=True)
    d.text(done + BLOCK / 2, y + 46, "start, at any moment", anchor="middle", bold=True)
    d.text(560, y + 28, "One build: 6.29 ms", size=15, bold=True)
    d.text(560, y + 50, "The next, same start code: 7.74 ms", size=15, bold=True)

    panel(d, 254, 212)
    d.text(44, 282, "After: it waits for a new block, then half a block more", size=15, bold=True)
    y, done = 370, 240
    time_line(d, y, done)
    tick = FIRST + 2 * BLOCK
    start = tick + BLOCK / 2
    d.dot(done, y - 23)
    d.wire((done, y - 23), (tick - 3, y - 23), kind="digital", arrow=True)
    d.text(tick - 10, y - 62, "wait for a new block", anchor="end")
    d.wire((tick + 3, y - 23), (start, y - 23), kind="digital", arrow=True)
    d.text(tick + 8, y - 62, "half a block")
    d.wire((done, y + 28), (done, y + 3), arrow=True)
    d.text(done, y + 46, "preparations done,", anchor="middle")
    d.text(done, y + 64, "at any moment", anchor="middle")
    d.wire((start, y + 28), (start, y + 3), kind="analog", arrow=True)
    d.text(start, y + 46, "fill the line with silence and start", anchor="middle", bold=True)
    d.text(start, y + 66, "7.75, 7.73, 7.73 ms", size=15, anchor="middle", bold=True)
    d.text(start, y + 85, "with longer preparations: 7.73, 7.73 ms", anchor="middle")
    d.text(24, 490, "Dashed lines: a new block is ready, every 1.45 ms. An illustration, not to scale.", color=INK)
    d.text(24, 509, "The delays were measured on the box, without the echo time itself.", color=SOFT)
    return d
