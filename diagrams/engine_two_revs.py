"""Engine speed recorded in the car, and the tempo that the clock would make of it.

One recording of 380 answers in 13.7 seconds, drawn evenly spaced. The tempo is calculated with the rule
and the glide of the car tempo project, which is not public.
"""

from sketch import SOFT, Drawing

SECONDS = 13.66
SPEED = (
    1161, 1144, 1132, 1103, 1086, 1073, 1050, 1042, 1037, 1035, 1033, 1034, 1022, 1011, 1008, 1002, 997, 1002, 1001, 1005,
    1001, 1006, 1007, 1005, 1007, 1007, 1004, 1004, 1002, 1003, 996, 994, 996, 993, 994, 993, 989, 993, 992, 994,
    994, 996, 994, 994, 1000, 1036, 1088, 1168, 1339, 1585, 1664, 1827, 1984, 2136, 2496, 2703, 2882, 3062, 3217, 3389,
    3790, 3946, 4124, 4294, 4488, 4795, 4942, 5056, 5137, 5190, 5218, 5199, 5153, 5088, 5014, 4838, 4734, 4666, 4598, 4516,
    4369, 4307, 4246, 4186, 4107, 3985, 3939, 3876, 3814, 3733, 3638, 3577, 3519, 3460, 3429, 3364, 3272, 3210, 3153, 3116,
    3058, 2964, 2929, 2872, 2836, 2754, 2722, 2671, 2638, 2599, 2512, 2471, 2440, 2410, 2362, 2335, 2272, 2243, 2214, 2179,
    2090, 2060, 2030, 2003, 1974, 1942, 1895, 1861, 1828, 1798, 1772, 1746, 1696, 1665, 1656, 1630, 1614, 1566, 1553, 1526,
    1509, 1475, 1454, 1441, 1418, 1408, 1370, 1359, 1347, 1326, 1318, 1307, 1279, 1267, 1261, 1242, 1232, 1210, 1173, 1160,
    1142, 1132, 1122, 1114, 1107, 1096, 1087, 1078, 1064, 1051, 1040, 1033, 1014, 1017, 1018, 1021, 1018, 1020, 978, 1075,
    1135, 1324, 1608, 1784, 1956, 2116, 2277, 2427, 2832, 3016, 3184, 3361, 3725, 3908, 4101, 4330, 4506, 4916, 5104, 5276,
    5464, 5603, 5788, 5802, 5760, 5692, 5624, 5438, 5354, 5272, 5172, 5010, 4929, 4850, 4772, 4712, 4562, 4503, 4431, 4372,
    4316, 4247, 4134, 4077, 4020, 3963, 3908, 3799, 3744, 3692, 3637, 3582, 3554, 3441, 3413, 3358, 3305, 3281, 3174, 3144,
    3089, 3060, 3008, 2977, 2894, 2847, 2817, 2744, 2713, 2666, 2639, 2610, 2535, 2503, 2476, 2434, 2405, 2342, 2311, 2284,
    2238, 2212, 2182, 2125, 2098, 2062, 2006, 1976, 1942, 1911, 1874, 1848, 1793, 1784, 1756, 1726, 1697, 1683, 1622, 1608,
    1574, 1556, 1524, 1470, 1452, 1427, 1412, 1371, 1361, 1337, 1324, 1310, 1266, 1256, 1236, 1221, 1186, 1157, 1127, 1118,
    1102, 1094, 1085, 1055, 1044, 1038, 1024, 1013, 1011, 990, 991, 986, 984, 976, 976, 977, 972, 972, 980, 949,
    908, 875, 785, 785, 732, 677, 677, 620, 560, 560, 493, 493, 424, 424, 344, 344, 344, 344, 236, 236,
    236, 236, 236, 236, 236, 236, 236, 236, 236, 236, 236, 236, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
)


def tempo(rpm):
    return max(56, min(240, 56 + (rpm - 800) * 184 / 5200))


def clock():
    """Goes from tick to tick, 15 percent of the way to the new tempo each time, at most 6 BPM."""
    bpm, at, points = tempo(SPEED[0]), 0.0, []
    while at < SECONDS:
        wanted = tempo(SPEED[min(len(SPEED) - 1, int(at / SECONDS * (len(SPEED) - 1)))])
        bpm += max(-6, min(6, 0.15 * (wanted - bpm)))
        points.append((at, bpm))
        at += 60 / bpm / 24
    return points


def draw():
    d = Drawing(
        900, 560,
        "Two pushes on the gas pedal, then the engine stops",
        "Two charts over the same 13.7 seconds. Top, the engine speed recorded in the parked car: about 1,000 turns a minute at rest, "
        "a push on the gas pedal to 5,218 and back in about 4 seconds, a second push to 5,802, and then the engine stops and "
        "its speed falls to 0. Bottom, the tempo calculated from it: about 63 BPM at rest, 209 BPM at the first push, 229 at the second, and "
        "56 BPM, the lowest tempo, when the engine stops. A dashed line shows the tempo without the glide. The blue line, with the "
        "glide, follows it a little later when the engine speeds up. Below 200 turns a minute the program sends MIDI Stop, at 12.7 seconds. "
        "The engine speed is measured, the tempo is calculated, and nobody has heard it on the drum machine yet.",
    )
    step = SECONDS / (len(SPEED) - 1)
    top = d.chart(80, 104, 870, 264, (0, 14), (0, 6000))
    top.y_axis({0: "0", 2000: "2,000", 4000: "4,000", 6000: "6,000"}, "")
    d.text(24, 72, "Engine speed, turns a minute (measured in the car)", size=15, bold=True)
    top.curve([(n * step, v) for n, v in enumerate(SPEED)], kind="plain")
    d.text(top.x(2.95), 122, "5,218")
    d.text(top.x(7.65), 122, "5,802")
    d.text(top.x(11.6), 200, "engine stops")
    low = d.chart(80, 334, 870, 484, (0, 14), (40, 240))
    low.y_axis({60: "60", 120: "120", 180: "180", 240: "240"}, "")
    d.text(24, 306, "Tempo, BPM (calculated, not yet heard on the drum machine)", size=15, bold=True)
    low.curve([(n * step, tempo(v)) for n, v in enumerate(SPEED)], kind="digital")
    low.curve(clock())
    d.text(low.x(3.2), 362, "209 BPM")
    d.text(low.x(7.95), 352, "229 BPM")
    d.wire((low.x(12.7), 452), (low.x(12.7), 480))
    d.text(low.x(12.7), 444, "MIDI Stop", anchor="middle")
    low.x_axis({n: str(n) for n in range(0, 15, 2)}, "seconds")
    d.wire((330, 528), (364, 528), kind="analog")
    d.text(372, 533, "with the glide", color=SOFT)
    d.wire((500, 528), (534, 528), kind="digital")
    d.text(542, 533, "without it", color=SOFT)
    return d
