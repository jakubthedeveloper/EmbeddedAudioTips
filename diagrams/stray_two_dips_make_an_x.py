"""What the serial wire does during one character at 115200 baud: x, w and a single dip.

Calculated: 1 start bit (low), 8 data bits, the lowest first, 1 stop bit (high); one bit is 1 / 115200 s = 8.68 us.
x = 0x78, w = 0x77. A single dip of 1 to 9 bits gives 0xFF, 0xFE, 0xFC, 0xF8, 0xF0, 0xE0, 0xC0, 0x80 or 0x00.
"""

from sketch import GLOW, RULE, SOFT, Drawing

BIT_US = 1e6 / 115200
LEFT, STEP = 250, 40
REST = 2  # bits of rest drawn before and after


def levels(code):
    return [0] + [code >> i & 1 for i in range(8)] + [1]


def row(d, y, code, title, note, kind):
    high, low = y, y + 46
    bits = [1] * REST + levels(code) + [1] * REST
    for i in range(11):
        x = LEFT + (REST + i) * STEP
        d.parts.append(f'<path d="M{x},{high}V{low}" stroke="{RULE}" stroke-width="1"/>')
    points = []
    for i, level in enumerate(bits):
        height = high if level else low
        points += [(LEFT + i * STEP, height), (LEFT + (i + 1) * STEP, height)]
    start = 0
    while start < len(bits):
        end = start
        while end < len(bits) and bits[end] == bits[start]:
            end += 1
        x1, x2 = LEFT + start * STEP, LEFT + end * STEP
        if bits[start] and start > 0 and end < len(bits):
            d.text((x1 + x2) / 2, high - 8, f"{(end - start) * BIT_US:.0f}", anchor="middle")
        if not bits[start]:
            d.parts.append(f'<rect x="{x1}" y="{high}" width="{x2 - x1}" height="46" fill="{GLOW}" opacity="0.6"/>')
            d.text((x1 + x2) / 2, low + 20, f"{(end - start) * BIT_US:.0f}", anchor="middle")
        start = end
    d.wire(*points, kind=kind)
    d.text(24, y + 20, title, size=16, bold=True)
    d.text(24, y + 42, note, color=SOFT)


def draw():
    d = Drawing(
        900, 460,
        "Two dips on the wire make an x",
        "The voltage on the serial wire during one character, for three cases. At rest the wire is high, 3.3 volts. For the letter x "
        "it dips twice: low for 35 microseconds, high for 35, and low for 9. For the letter w it dips three times, "
        "9 microseconds each, with 26 between them. A single dip on its own, however long, gives no letter. The one drawn "
        "is 35 microseconds long. Calculated for 115200 baud. The noise on my box was not recorded.",
    )
    d.text(LEFT + REST * STEP + 5 * STEP, 62, "one character, 87 µs", anchor="middle", color=SOFT)
    d.text(LEFT + 14 * STEP + 12, 105, "3.3 V", color=SOFT)
    d.text(LEFT + 14 * STEP + 12, 146, "0 V", color=SOFT)
    row(d, 100, ord("x"), "The letter x", "two dips: echo off", "analog")
    row(d, 208, ord("w"), "The letter w", "three dips: echo on", "plain")
    row(d, 316, 0xF8, "One dip", "on its own: no letter", "plain")
    d.text(24, 418, "The numbers are microseconds. Calculated for 115200 baud.\n"
           "The noise on my box was not recorded.", color=SOFT)
    return d
