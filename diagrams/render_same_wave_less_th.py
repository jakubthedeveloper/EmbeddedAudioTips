"""A recorded voice counting, at "three", through the reverb of DubVoxBox without and with its cut of the high tones.

Rendered with the code of the DubVoxBox repository (main, ca0e94b): count-three.wav, 0.1 s of silence before it,
into PlateReverb at level 1 and 1.9 s, once with the high-cut at PLATE_HIGH_CUT_OFF_HZ and once at 6000 Hz.
The outlines are the highest and the lowest sample, in thousandths of full scale, of 120 columns over 1.5 s.
The energy from 4 to 9 kHz over the whole 3 s is 3.5 dB lower with the cut and the level of the whole sound
0.1 dB lower. The recording is by MrSeriousss, freesound.org/s/587506, CC BY 4.0.
"""

from sketch import FILLS, KINDS, SOFT, Drawing

OPEN = (
    (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0),
    (2, -4), (6, -6), (4, -8), (11, -18), (23, -16), (27, -24), (37, -30), (47, -64), (67, -64), (72, -75), (68,
    -72), (87, -98), (113, -113), (134, -110), (105, -90), (104, -88), (83, -90), (115, -97), (112, -101), (107,
    -98), (100, -84), (103, -98), (115, -114), (102, -109), (127, -81), (122, -124), (105, -112), (101, -113), (103,
    -92), (90, -96), (134, -122), (95, -188), (93, -134), (120, -121), (103, -177), (115, -122), (127, -107), (77,
    -150), (75, -138), (108, -116), (124, -65), (72, -108), (152, -66), (84, -96), (125, -119), (66, -147), (99,
    -111), (121, -135), (97, -99), (123, -98), (104, -88), (151, -80), (46, -145), (126, -133), (107, -157), (147,
    -186), (63, -135), (101, -140), (145, -108), (180, -130), (120, -130), (76, -82), (93, -110), (100, -105), (77,
    -113), (121, -72), (68, -85), (54, -84), (52, -88), (69, -44), (78, -68), (41, -54), (35, -46), (58, -46), (47,
    -43), (49, -48), (54, -30), (25, -63), (77, -61), (38, -44), (41, -45), (31, -55), (36, -19), (38, -17), (21,
    -43), (28, -22), (36, -28), (25, -34), (30, -35), (40, -36), (31, -31), (32, -37), (41, -17), (32, -25), (13,
    -29), (15, -20), (30, -16), (26, -25), (15, -26), (22, -16), (17, -27), (21, -26), (17, -17), (23, -11), (16,
    -20), (21, -21),
)
CUT = (
    (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0),
    (2, -4), (6, -6), (4, -8), (11, -18), (22, -16), (26, -23), (37, -29), (45, -58), (66, -62), (70, -72), (65,
    -67), (85, -97), (111, -111), (131, -109), (103, -89), (100, -86), (79, -89), (112, -93), (109, -99), (104,
    -96), (99, -83), (101, -96), (114, -112), (100, -106), (124, -80), (121, -121), (103, -110), (98, -111), (103,
    -90), (88, -95), (131, -118), (92, -183), (90, -130), (117, -111), (99, -159), (104, -112), (123, -96), (63,
    -144), (55, -128), (94, -107), (111, -54), (54, -100), (137, -54), (79, -88), (112, -108), (55, -133), (89,
    -99), (107, -121), (95, -89), (117, -87), (97, -84), (142, -76), (43, -137), (123, -129), (101, -152), (142,
    -185), (60, -132), (96, -138), (139, -103), (177, -124), (119, -127), (73, -77), (89, -107), (97, -103), (74,
    -108), (115, -70), (65, -81), (50, -79), (49, -87), (66, -43), (75, -66), (38, -53), (34, -43), (55, -44), (44,
    -42), (48, -47), (51, -28), (24, -62), (77, -60), (37, -42), (39, -44), (29, -53), (35, -17), (37, -16), (20,
    -42), (27, -21), (35, -27), (25, -32), (29, -35), (40, -35), (30, -30), (32, -36), (41, -17), (31, -24), (12,
    -29), (14, -19), (29, -15), (25, -25), (15, -25), (21, -16), (16, -27), (20, -25), (17, -17), (23, -11), (15,
    -20), (20, -21),
)

BAR_FULL = 210  # pixels for the energy without the cut


def outline(d, left, middle, columns, kind):
    width, scale = 420, 0.3
    step = width / len(columns)
    top = [f"{left + (i + 0.5) * step:.1f},{middle - high * scale:.1f}" for i, (high, _) in enumerate(columns)]
    low = [f"{left + (i + 0.5) * step:.1f},{middle - deep * scale:.1f}" for i, (_, deep) in enumerate(columns)]
    d.parts.append(
        f'<polygon points="{" ".join(top + low[::-1])}" fill="{FILLS[kind]}" stroke="{KINDS[kind][0]}" stroke-width="1"/>'
    )


def bar(d, y, share, label, kind):
    d.parts.append(
        f'<rect x="620" y="{y - 14}" width="{BAR_FULL * share:.1f}" height="28" rx="4" fill="{FILLS[kind]}" '
        f'stroke="{KINDS[kind][0]}" stroke-width="1.5"/>'
    )
    d.text(620, y + 36, label)


def draw():
    d = Drawing(
        900, 400,
        "Almost the same picture, but less \"th\"",
        "A recorded voice counting, at three, twice, and only its reverb. Above without a cut of the high tones, below with the cut "
        "at 6 kilohertz that I chose by ear. Left, the outlines of the two waves over the first 1.5 seconds, which look almost "
        "the same. Right, how strong the range of the th is, from 4 to 9 kilohertz: with the cut it is 3.5 decibels "
        "lower, while the whole sound is only 0.1 decibels lower. The SPACE knob is at maximum. Measured in two files made for this drawing with the reverb code of the box.",
    )
    d.text(150, 62, "A recorded voice counting, at \"three\",\nonly its reverb, first 1.5 seconds", color=SOFT)
    d.text(620, 72, "Strength from 4 to 9 kHz (\"th\")", color=SOFT)
    d.text(24, 135, "As it was", size=16, bold=True)
    d.text(24, 157, "no cut", color=SOFT)
    outline(d, 150, 142, OPEN, "digital")
    bar(d, 134, 1, "the reference", "digital")
    d.text(24, 265, "Chosen", size=16, bold=True)
    d.text(24, 287, "cut at 6 kHz", color=SOFT)
    outline(d, 150, 272, CUT, "analog")
    bar(d, 264, 10 ** (-3.5 / 20), "3.5 dB weaker", "analog")
    d.text(24, 358, "The level of the whole sound differs by only 0.1 dB. The bars show amplitude. SPACE at maximum.\n"
           "Measured in two files made for this drawing with the reverb code of the box.", color=SOFT)
    return d
