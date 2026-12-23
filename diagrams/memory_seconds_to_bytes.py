"""How much memory an echo needs, and how long an echo fits inside the ESP32. Calculated.

The two limits are the largest free pieces of DubVoxBox's internal memory, before and after
the reverb took its place (docs/device/stage-2.md, section D1).
"""

from sketch import INK, SOFT, Drawing

RATE = 44_100
BEFORE, AFTER = 110_580, 47_092


def draw():
    d = Drawing(
        900, 500,
        "How long an echo fits inside?",
        "A chart of bytes against seconds of a mono echo at 44,100 samples a second, for the sound alone, calculated. With 4 bytes per "
        "sample one second takes 176,400 bytes and 1.5 seconds take 264,600. With 2 bytes per sample it is half as "
        "much. The largest free piece inside my ESP32 was 110,580 bytes, enough for 0.63 or 1.25 seconds. After the "
        "reverb took its place it was 47,092 bytes, enough for 0.27 or 0.53 seconds. At 120 BPM one beat is 0.5 seconds. "
        "The echo in my box also stores a tape position for each sample, which doubles it.",
    )
    d.text(24, 58, "Sound only, one channel at 44,100 samples a second, calculated. The two limits were measured in my box.", color=SOFT)
    chart = d.chart(100, 110, 700, 400, (0, 1.5), (0, 300_000))
    chart.y_axis({v: f"{v:,}" for v in (0, 100_000, 200_000, 300_000)}, "bytes")
    chart.x_axis({0: "0", 0.5: "0.5 s", 1: "1 s", 1.5: "1.5 s"}, "length of the echo")
    d.text(chart.x(0.5), 440, "one beat at 120 BPM", anchor="middle", color=SOFT)
    for limit in (BEFORE, AFTER):
        d.wire((chart.left, chart.y(limit)), (chart.right, chart.y(limit)), kind="power")
    d.text(712, chart.y(BEFORE) - 8, "largest free piece\ninside: 110,580", size=14)
    d.text(712, chart.y(AFTER) - 8, "with the reverb\nthere: 47,092", size=14)
    for size, kind in ((4, "analog"), (2, "digital")):
        chart.curve([(0, 0), (1.5, 1.5 * RATE * size)], kind=kind)
        for limit in (BEFORE, AFTER):
            d.dot(chart.x(limit / RATE / size), chart.y(limit), kind=kind)
    d.text(712, chart.y(264_600) + 5, "4 bytes per sample:\n264,600", size=14, bold=True, color=INK)
    d.text(712, chart.y(132_300) - 16, "2 bytes: 132,300", size=14, bold=True, color=INK)
    d.text(chart.x(BEFORE / RATE / 4) - 10, chart.y(BEFORE) - 10, "0.63 s", anchor="end")
    d.text(chart.x(BEFORE / RATE / 2) - 4, chart.y(BEFORE) - 10, "1.25 s", anchor="end")
    d.text(chart.x(AFTER / RATE / 4) - 10, chart.y(AFTER) - 10, "0.27 s", anchor="end")
    d.text(chart.x(AFTER / RATE / 2) + 6, chart.y(AFTER) + 20, "0.53 s")
    d.text(24, 484, "Outside, 4,192,124 free bytes would hold almost 24 seconds of sound at 4 bytes per sample.")
    return d
