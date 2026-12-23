"""The same tone in two recordings of a series, one with flat tops and one round.

Samples from two recordings of DubVoxBox tools/codec_check.py (sine-1k.wav, 48 kHz, 2026-12-18),
one wave each, repeated. The harmonics are from the same recordings.

docs/device/stage-2.md, D4, blames the gain stage in front of the codec. The recordings say no: the
codec's meter read peak -26.5 and RMS -29.6 dBFS, 3.1 dB apart as in a sine (the flat wave: 1.3),
and the echo alone, after the tone stops, has its 3rd harmonic below -44 dB. The gain stage feeds
both paths, so the wave was cut after the split. GAIN and the mixer both changed between the two.
"""

from sketch import SOFT, Drawing

BEFORE = (
    -0.04, 0.13, 0.3, 0.44, 0.49, 0.49, 0.5, 0.51, 0.51, 0.52, 0.52, 0.52, 0.52, 0.52, 0.52, 0.52,
    0.52, 0.52, 0.52, 0.52, 0.51, 0.47, 0.36, 0.22, 0.06, -0.11, -0.27, -0.43, -0.5, -0.5, -0.5, -0.51,
    -0.51, -0.52, -0.52, -0.52, -0.52, -0.52, -0.52, -0.52, -0.53, -0.53, -0.54, -0.54, -0.54, -0.48, -0.35, -0.2,
)
AFTER = (
    -0.03, 0.07, 0.17, 0.27, 0.37, 0.46, 0.54, 0.61, 0.67, 0.72, 0.76, 0.78, 0.79, 0.79, 0.78, 0.75,
    0.71, 0.65, 0.59, 0.51, 0.43, 0.34, 0.24, 0.14, 0.04, -0.07, -0.17, -0.27, -0.36, -0.45, -0.54, -0.61,
    -0.67, -0.72, -0.76, -0.78, -0.8, -0.79, -0.78, -0.75, -0.71, -0.65, -0.59, -0.51, -0.43, -0.34, -0.24, -0.14,
)
SAMPLES_PER_MS = 48


def wave(d, left, title, samples, notes):
    d.text(left, 74, title, size=15, bold=True)
    chart = d.chart(left + 46, 118, left + 400, 300, (0, 2.5), (-1, 1))
    chart.y_axis({1: "1", 0: "0", -1: "\u22121"}, "\u22121 and 1: the most a recording can hold")
    chart.x_axis({0: "0", 1: "1", 2: "2"}, "milliseconds")
    count = int(2.5 * SAMPLES_PER_MS) + 1
    chart.curve([(n / SAMPLES_PER_MS, samples[n % len(samples)]) for n in range(count)])
    d.text(left, 368, notes)


def draw():
    d = Drawing(
        900, 482,
        "Every check passed, and the wave was flat",
        "Two measured waves of the same 1 kHz tone at the output of my echo box. Before, with GAIN higher: the tops are "
        "cut off flat at about half of what the recording can hold, with the highest point at -5.2 dBFS. The codec "
        "counted 0 samples cut off. The 3rd harmonic of this wave is at -12 dB. After, with GAIN lower and the mixer "
        "set differently: the wave is round, although it is higher, with the highest point at -1.9 dBFS. The codec "
        "counted 0 again, and the 3rd harmonic is at -71 dB. The codec got a round wave. It was cut off later, on the "
        "analog way out, where no counter looks.",
    )
    wave(d, 24, "Before: GAIN higher", BEFORE,
         "Highest point in the recording: \u22125.2 dBFS\nCut off, counted at the codec: 0 samples\n3rd harmonic of this wave: \u221212 dB")
    wave(d, 474, "After: GAIN lower, mixer set differently", AFTER,
         "Highest point in the recording: \u22121.9 dBFS\nCut off, counted at the codec: 0 samples\n3rd harmonic of this wave: \u221271 dB")
    d.text(24, 440, "The codec got a round wave. It was cut off later, on the analog way out, where no counter looks.", bold=True)
    d.text(24, 463, "Measured: 1 kHz at \u221220 dBFS, recorded at the output of the box, through the mixer.", color=SOFT)
    return d
