# «مين الكداب؟» → NEW FORMAT (owner 29/11 22:40): an event happens → investigation → the detective says «أنا عرفت» → the audience is asked,
# the answer is NOT said. Case 17 «جرس الساعة ٣» (idea approved 22:42 «حلو»; voices approved 22:52, Z4 v3 = owner's pick).
# Place: canonical stairwell s1e1/bg/stairs_1080.png (night grade) — Nana's door on the LEFT (with its plaque), the newel post, the wall clock.
# Code-drawn: door leaf opening, bell button, red kite string, flour patch, paw dots, the cat «مشمش» (bell collar), chair, kite + spool.
# CLUES (all shown before the ask): ① the cat's collar jingle «تشن تشن» is heard just before every ring (and the cat crosses the landing in the
# evening shot, jingling) ② flour: no shoe prints, only tiny dots by the wall ③ a string on the bell button, its end chewed ④ it is the red
# string Shatta tied to the newel. ANSWER (opens case 18): مشمش — Nana's cat plays with Shatta's forgotten kite string at night → the bell.
import sys; sys.path.insert(0, next(str(p / "s1e1") for p in __import__("pathlib").Path(__file__).resolve().parents if (p / "s1e1" / "paths.py").is_file())); from paths import ROOT, DELIVERY
exec(open(ROOT + "/trend/01/kit.py", encoding="utf-8").read())
from PIL import ImageFont, ImageChops
sys.path.insert(0, ROOT + "/s2"); import vnative as VN
os.chdir(ROOT + "/kaddab/17")
LZ = ROOT + "/brand/fonts/Lalezar-Regular.ttf"; DJ = ROOT + "/brand/fonts/DejaVuSans-Bold.ttf"
TXT = {"Z0": "إجابة القضية اللي فاتت… البواب! إيده بتوصل للخط الأحمر.",
       "N1": "تالت ليلة… الجرس بيرن الساعة تلاتة… ومفيش حد!",
       "Z1": "الليلادي… هنمسكه.",
       "S1": "هربط الخيط هنا… وأطلع أجيب الطيارة.",
       "B1": "اللي هيطلع… هديله بالمغرفة ع قفاه!",
       "T1": "مفيش حد!… تاني!",
       "Z2": "مفيش ولا أثر جزمة في الدقيق.",
       "Z3": "بس فيه نقط صغيرة… جنب الحيطة.",
       "Z4": "وفيه خيط مربوط في الجرس… وآخره متاكل!",
       "S2": "أنا ماليش دعوة… أنا كنت نايم!",
       "B2": "مين؟! مين؟! أنا صاحي أهو!",
       "Z5": "أنا عرفت مين اللي بيرن الجرس كل ليلة… إنت كمان عرفت؟ لو عرفت… اكتب في التعليقات!"}
KEYS = list(TXT)
WHO = {"Z0": "zalata", "N1": "nana", "Z1": "zalata", "S1": "shatta", "B1": "bondo2", "T1": "tota", "Z2": "zalata", "Z3": "zalata",
       "Z4": "zalata", "S2": "shatta", "B2": "bondo2", "Z5": "zalata"}
NAME = {"zalata": ("زلطة", (140, 220, 120)), "tota": ("توتة", (255, 130, 190)), "nana": ("نعناعة", (150, 140, 255)),
        "shatta": ("شطة", (255, 140, 80)), "bondo2": ("البواب", (230, 170, 110))}
EXPR = {"Z0": "smug", "N1": "scared", "Z1": "angry", "S1": "happy", "B1": "angry", "T1": "shock", "Z2": "flat", "Z3": "neutral",
        "Z4": [(0, "neutral"), (0.55, "shock")], "S2": "scared", "B2": "shock", "Z5": [(0, "smug"), (0.45, "happy")]}
load_lines(KEYS)
CHV = {k: VN.chunk_times(TXT[k], ENV[k], FPS) for k in KEYS}
VN.set_font(LZ); VN.NAMES.update(NAME)

STA0 = _ld(ROOT + "/s1e1/bg/stairs_1080.png")
STE = ImageEnhance.Brightness(STA0).enhance(0.82)                                     # evening (wall lamp on)
STN = ImageChops.multiply(ImageEnhance.Brightness(STA0).enhance(0.42), Image.new("RGB", (1920, 1080), (150, 170, 235)))   # 3 a.m.
C16 = [Image.open(f"c16/m{i:03d}.jpg").convert("RGB") for i in range(len([f for f in os.listdir("c16") if f.endswith(".jpg")]))]
def W2S(cam, x, y): x0, y0, z = cam; return (x - x0) * z, (y - y0) * z

# ---------------- geometry (world = 1920x1080 stairwell) ----------------
DOOR = (206, 112, 366, 900)        # Nana's door leaf (left wall)
BELL = (432, 548)                  # bell button right of the door frame
NEWEL = (826, 600)                 # where the string is tied on the newel post
FLOOR = 985
FLOUR = (300, 990, 175, 40)        # flour patch in front of the door
CLOCK = (1536, 124, 92)            # the wall clock of the picture (centre, radius)
LAMP = (472, 222)
PAWS = [(452 + i * 38, 962 - (i % 2) * 7) for i in range(9)]      # tiny paw dots along the wall base, door → newel
NANA_D = (300, 950, 1.75); ZAL_FLOUR = (560, 990, 1.8); SH_TIE = (880, 985, 1.8); BD_CHAIR = (1560, 900, 1.7)
TOTA_IN = (1080, 995, 1.8); ZAL_IN = (700, 995, 1.8); SH_IN = (1240, 990, 1.8)

# ---------------- timeline ----------------
lines.clear(); shots.clear(); sfx.clear(); shakes.clear()
C_ = lambda cx, cy, z: (cx, cy, z)
t = say(0.3, "Z0") + 0.3
shot("ans", 0.0, t, None, v=None); ANS_END = t
# HOOK — 3 a.m.: clock → ding-dong → the door opens on an empty landing
HK = t; shot("clock", t, t + 1.9, C_(CLOCK[0], CLOCK[1] + 30, 4.2), C_(CLOCK[0], CLOCK[1] + 30, 4.6), v=(C_(CLOCK[0], CLOCK[1] + 60, 5.2), C_(CLOCK[0], CLOCK[1] + 60, 5.6)), night=True, tin="zoom")
CLK1 = (t, t + 1.4); JING1 = t + 1.15; RING1 = t + 1.55; t += 1.9
DOPEN1 = (t + 0.2, t + 1.0)
shot("st", t, t + 1.6, C_(520, 560, 1.35), C_(470, 560, 1.5), v=(C_(470, 640, 2.0), C_(430, 640, 2.1)), night=True, tin="whip")
t += 1.6; s = t; t = say(t + 0.05, "N1") + 0.3
shot("st", s, t, C_(330, 600, 2.3), C_(330, 610, 2.55), v=(C_(320, 640, 2.6), C_(320, 640, 2.8)), night=True)
EMPTY = (t, t + 1.3)                                                  # POV: Nana's lantern on the empty landing
shot("st", t, t + 1.3, C_(900, 620, 1.25), C_(980, 620, 1.3), v=(C_(880, 680, 1.95), C_(940, 680, 2.0)), night=True, pov=True)
t += 1.3; DCLOSE1 = (t - 0.6, t)
# next night
shot("card", t, t + 1.4, None, v=None, l1="الليلة اللي بعدها…", l2="الساعة ١١ بالليل"); t += 1.4
FLOUR_T = (t, t + 2.6)
shot("st", t, t + 2.6, C_(560, 640, 1.25), C_(520, 660, 1.45), v=(C_(540, 700, 2.0), C_(470, 700, 2.1)), tin="fade")
t += 2.6; s = t; t = say(t, "Z1") + 0.25
shot("st", s, t, C_(ZAL_FLOUR[0] + 20, 650, 2.4), C_(ZAL_FLOUR[0] + 20, 650, 2.6), v=(C_(ZAL_FLOUR[0] + 10, 700, 2.7), C_(ZAL_FLOUR[0] + 10, 700, 2.9)), tin="whip")
DOWN = (t, t + 2.2)                                                   # Shatta comes down the stairs with his kite (motivated: on his way to the roof → forgot the spool)
shot("st", t, t + 2.2, C_(1060, 600, 1.2), C_(980, 640, 1.35), v=(C_(1150, 600, 1.9), C_(950, 720, 2.0)), tin="whipl")
t += 2.2; s = t; t = say(t, "S1") + 0.15; TIE = (s, t)
CAT = (s + 0.4, s + 4.2)                                              # the cat crosses the landing behind him, jingling (plant)
shot("st", s, t, C_(860, 640, 1.9), C_(860, 650, 2.05), v=(C_(860, 700, 2.4), C_(860, 700, 2.5)))
UP = (t, t + 1.7)
shot("st", t, t + 1.7, C_(860, 600, 1.3), C_(980, 560, 1.25), v=(C_(880, 700, 2.0), C_(1100, 560, 2.0)))
t += 1.7; s = t; t = say(t + 0.05, "B1") + 0.2
shot("st", s, t, C_(BD_CHAIR[0], 640, 2.2), C_(BD_CHAIR[0], 650, 2.45), v=(C_(BD_CHAIR[0], 660, 2.6), C_(BD_CHAIR[0], 660, 2.8)), tin="whip")
SNORE = t; shot("st", t, t + 1.5, C_(BD_CHAIR[0] - 40, 640, 2.2), C_(BD_CHAIR[0] - 40, 640, 2.2), v=(C_(BD_CHAIR[0], 660, 2.6), C_(BD_CHAIR[0], 660, 2.6))); t += 1.5
# 3 a.m. again
CLK2 = (t, t + 1.6); shot("clock", t, t + 2.0, C_(CLOCK[0], CLOCK[1] + 30, 4.2), C_(CLOCK[0], CLOCK[1] + 30, 4.7), v=(C_(CLOCK[0], CLOCK[1] + 60, 5.2), C_(CLOCK[0], CLOCK[1] + 60, 5.7)), night=True, tin="fade")
t += 2.0; DARK = (t, t + 2.4); JING2 = t + 0.6; GLINT = (t + 0.5, t + 1.6); RING2 = t + 1.9
shot("st", t, t + 2.4, C_(760, 620, 1.2), C_(760, 620, 1.28), v=(C_(800, 700, 1.9), C_(800, 700, 1.95)), night=True)
shakes.append((RING2, 7)); t += 2.4
DOPEN2 = (t, t + 0.7); RUN = (t + 0.2, t + 2.0)
shot("st", t, t + 2.1, C_(760, 600, 1.15), C_(700, 610, 1.2), v=(C_(700, 680, 1.85), C_(640, 680, 1.95)), night=True, tin="whip")
t += 2.1; s = t; t = say(t, "T1") + 0.2
shot("st", s, t, C_(TOTA_IN[0], 680, 2.4), C_(TOTA_IN[0], 680, 2.7), v=(C_(TOTA_IN[0], 760, 2.8), C_(TOTA_IN[0], 760, 3.0)), night=True, ease="crash", tin="whip")
# investigation (Zalata's torch)
s = t; t = say(t + 0.1, "Z2") + 0.2; INS_FLOUR = (s, t)
shot("st", s, t, C_(300, 900, 3.0), C_(330, 900, 3.2), v=(C_(300, 900, 3.4), C_(330, 900, 3.5)), night=True, torch=(300, 985))
s = t; t = say(t + 0.05, "Z3") + 0.2; INS_PAWS = (s, t)
shot("st", s, t, C_(560, 920, 3.4), C_(640, 920, 3.6), v=(C_(560, 930, 3.8), C_(660, 930, 3.9)), night=True, torch=(600, 960), tin="whip")
s = t; t = say(t + 0.05, "Z4") + 0.25; INS_BELL = (s, t)
shot("st", s, t, C_(BELL[0] + 40, BELL[1], 3.4), C_(BELL[0] + 40, BELL[1], 4.0), v=(C_(BELL[0] + 30, BELL[1] + 20, 3.8), C_(BELL[0] + 30, BELL[1] + 20, 4.3)), night=True, torch=BELL, tin="zoom")
STR_PAN = (t, t + 1.6)                                                 # follow the string from the bell to the newel (Shatta's red string)
shot("st", t, t + 1.6, C_(BELL[0] + 60, 580, 2.6), C_(NEWEL[0], NEWEL[1], 2.6), v=(C_(BELL[0] + 60, 600, 3.0), C_(NEWEL[0], NEWEL[1], 3.0)), night=True, torchpan=True)
t += 1.6; s = t; t = say(t, "S2") + 0.15
shot("st", s, t, C_(SH_IN[0], 650, 2.3), C_(SH_IN[0], 655, 2.5), v=(C_(SH_IN[0], 720, 2.7), C_(SH_IN[0], 720, 2.85)), night=True, tin="whip")
s = t; t = say(t + 0.1, "B2") + 0.15; WAKE = s
shot("st", s, t, C_(BD_CHAIR[0], 640, 2.3), C_(BD_CHAIR[0], 640, 2.6), v=(C_(BD_CHAIR[0], 660, 2.7), C_(BD_CHAIR[0], 660, 2.9)), night=True, ease="crash", tin="whip")
LAUGH_T = t - 0.1; shakes.append((s + 0.1, 8))
s = t; t = say(t + 0.6, "Z5") + 0.3; KNOW = s
shot("st", s, t, C_(ZAL_IN[0], 650, 2.2), C_(ZAL_IN[0], 640, 2.8), v=(C_(ZAL_IN[0], 700, 2.7), C_(ZAL_IN[0], 690, 3.2)), night=True, tin="whip", host=True)
shot("q", t, t + 3.2, None, v=None); t += 3.2
TOTAL = t

# ---------------- props ----------------
INKC = (25, 20, 18, 255); STRC = (220, 40, 50, 255)
def door_open(tt):
    for a, b in (DOPEN1, DOPEN2):
        if a <= tt < (DCLOSE1[1] if (a, b) == DOPEN1 else TOTAL):
            if (a, b) == DOPEN1 and tt >= DCLOSE1[0]: return 1 - ease(kk(tt, *DCLOSE1))
            return ease(kk(tt, a, b))
    return 0.0
def draw_door(p, cam, tt):
    o = door_open(tt)
    if o <= 0.01: return
    z = cam[2]; x0, y0, x1, y1 = DOOR
    a = W2S(cam, x0, y0); b = W2S(cam, x1, y1)
    p.rect(a[0], a[1], b[0], b[1], (34, 24, 16, 255), None)                                      # dark/warm inside
    g = W2S(cam, (x0 + x1) / 2, y0 + 260); p.ell(g[0], g[1], 60 * z, 220 * z, (90, 60, 30, 255), None)
    w = (x1 - x0) * (1 - 0.82 * o)                                                               # leaf swings inward (left hinge)
    q0 = W2S(cam, x0, y0); q1 = W2S(cam, x0 + w, y0 + 26 * o); q2 = W2S(cam, x0 + w, y1 - 20 * o); q3 = W2S(cam, x0, y1)
    p.poly([q0, q1, q2, q3], (70, 42, 26, 255), INKC, 3 * z)
    k = W2S(cam, x0 + w - 16, (y0 + y1) / 2); p.ell(k[0], k[1], 6 * z, 6 * z, (200, 160, 70, 255), INKC, 1.5 * z)
def draw_bell(p, cam, tt):
    z = cam[2]; a = W2S(cam, BELL[0] - 20, BELL[1] - 30); b = W2S(cam, BELL[0] + 20, BELL[1] + 30)
    p.rect(a[0], a[1], b[0], b[1], (175, 140, 70, 255), INKC, 2.5 * z, 6 * z)
    c = W2S(cam, *BELL); press = any(0 <= tt - r < 0.35 for r in (RING1, RING2))
    p.ell(c[0], c[1] + (2 * z if press else 0), 10 * z, 10 * z, (245, 240, 225, 255) if not press else (255, 220, 120, 255), INKC, 2 * z)
def string_pts(cam, tt, n=24):
    """bell → newel, sagging; before TIE nothing; between TIE and the night the string trails from the newel to the floor"""
    pts = []
    if tt < TIE[0] + 1.6: return pts
    if tt < DARK[0]:                                                                             # evening: tied on the newel, trailing on the floor
        for i in range(n + 1):
            u = i / n; x = lerp(NEWEL[0], 560, u); y = lerp(NEWEL[1], FLOOR - 6, min(1, u * 2.5)) if u < 0.4 else FLOOR - 6 + math.sin(u * 9) * 3
            pts.append(W2S(cam, x, y))
        return pts
    for i in range(n + 1):
        u = i / n; x = lerp(BELL[0] + 8, NEWEL[0], u); y = lerp(BELL[1] + 4, NEWEL[1], u) + math.sin(u * math.pi) * 70
        pts.append(W2S(cam, x, y))
    return pts
def draw_string(p, cam, tt):
    pts = string_pts(cam, tt)
    if pts: p.line(pts, STRC, max(1.5, 2.2 * cam[2] / 1.5))
    if tt >= DARK[0] and pts:                                                                    # wrapped knot + chewed frayed end at the bell
        z = cam[2]; c = W2S(cam, BELL[0] + 6, BELL[1] + 6)
        for i in range(3): p.arc(c[0], c[1], (11 + i * 2) * z, (6 + i) * z, 200, 340, STRC, 2 * z)
        for j in range(5):
            ang = math.radians(60 + j * 18); L = (14 + j % 2 * 6) * z
            p.line([(c[0] - 4 * z, c[1] + 10 * z), (c[0] - 4 * z + math.cos(ang) * L * 0.6, c[1] + 10 * z + math.sin(ang) * L)], STRC, 1.6 * z)
    if TIE[0] <= tt < DARK[0]:                                                                    # knot on the newel
        z = cam[2]; c = W2S(cam, *NEWEL); p.ell(c[0], c[1], 9 * z, 6 * z, STRC, INKC, 1.5 * z)
def flour_amount(tt):
    return 0 if tt < FLOUR_T[0] + 0.3 else ease(kk(tt, FLOUR_T[0] + 0.3, FLOUR_T[1] - 0.2))
def draw_flour(p, cam, tt):
    f = flour_amount(tt)
    if f <= 0: return
    z = cam[2]; cx, cy, rx, ry = FLOUR
    for i in range(18):
        r_ = np.random.default_rng(100 + i); dx = r_.uniform(-1, 1) * rx * 0.85; dy = r_.uniform(-1, 1) * ry * 0.6
        q = W2S(cam, cx + dx, cy + dy); rr = r_.uniform(30, 70) * f
        p.ell(q[0], q[1], rr * z, rr * 0.28 * z, (236, 232, 222, 200), None)
    if tt >= DARK[0]:                                                                            # tiny paw dots, close to the wall
        for i, (x, y) in enumerate(PAWS):
            q = W2S(cam, x, y); r = 2.3 * z
            for ox, oy in ((-3, -3), (0, -4.5), (3, -3)): p.ell(q[0] + ox * z, q[1] + oy * z, r * 0.7, r * 0.7, (95, 80, 65, 255), None)
            p.ell(q[0], q[1] + 1.5 * z, r * 1.25, r, (95, 80, 65, 255), None)
def flour_bag(p, cam, tt, hx, hy):
    z = cam[2]; p.rect(hx - 16 * z, hy - 6 * z, hx + 16 * z, hy + 34 * z, (235, 225, 200, 255), INKC, 2 * z, 4 * z)
    if FLOUR_T[0] + 0.3 <= tt < FLOUR_T[1] - 0.2:
        for i in range(8):
            u = ((tt * 3) + i / 8) % 1; p.ell(hx - 10 * z + math.sin(i * 3 + tt * 9) * 6 * z, hy + 36 * z + u * 160 * z, 2.5 * z, 2.5 * z, (245, 242, 235, 220), None)
def kite(p, cam, hx, hy, z):
    k = [(hx, hy - 120 * z), (hx + 48 * z, hy - 60 * z), (hx, hy + 10 * z), (hx - 48 * z, hy - 60 * z)]
    p.poly(k, (250, 200, 50, 255), INKC, 2.5 * z); p.poly([k[0], k[1], k[2]], (230, 60, 60, 255), INKC, 2.5 * z)
    p.line([k[0], k[2]], INKC, 2 * z); p.line([k[1], k[3]], INKC, 2 * z)
    for i in range(3): p.ell(hx + (6 - i * 8) * z, hy + (30 + i * 26) * z, 7 * z, 4 * z, (80, 160, 230, 255), INKC, 1.2 * z)
def spool(p, cam, hx, hy, z, cut=False):
    p.rect(hx - 11 * z, hy - 9 * z, hx + 11 * z, hy + 9 * z, (150, 100, 55, 255), INKC, 2 * z, 3 * z)
    p.rect(hx - 8 * z, hy - 6 * z, hx + 8 * z, hy + 6 * z, STRC, None)
    if cut: p.line([(hx + 8 * z, hy), (hx + 30 * z, hy + 22 * z)], STRC, 2 * z)
def chair(p, cam):
    z = cam[2]; x, y = BD_CHAIR[0], BD_CHAIR[1]
    a = W2S(cam, x - 70, y - 210); b = W2S(cam, x - 52, y + 90); p.rect(a[0], a[1], b[0], b[1], (110, 70, 40, 255), INKC, 2.5 * z)
    a = W2S(cam, x - 70, y - 8); b = W2S(cam, x + 60, y + 8); p.rect(a[0], a[1], b[0], b[1], (130, 84, 48, 255), INKC, 2.5 * z, 3 * z)
    for xx in (x - 66, x + 46):
        a = W2S(cam, xx, y + 8); b = W2S(cam, xx + 12, y + 92); p.rect(a[0], a[1], b[0], b[1], (110, 70, 40, 255), INKC, 2 * z)

CATC = (232, 150, 60, 255); CATD = (190, 105, 35, 255)
def draw_cat(p, cam, tt):
    if not (CAT[0] <= tt < CAT[1]): return
    u = kk(tt, *CAT); x = lerp(1440, 260, u); y = FLOOR - 4; z = cam[2]; S = 0.95 * z
    X, Y = W2S(cam, x, y); f = -1                                                                 # walking left
    for i, lx in enumerate((-26, -14, 16, 28)):
        ph = math.sin(tt * 16 + i * 1.7) * 7 * S
        p.line([(X + lx * S, Y - 28 * S), (X + lx * S + ph, Y)], INKC, 5 * S); p.line([(X + lx * S, Y - 28 * S), (X + lx * S + ph, Y)], CATC, 3 * S)
    p.ell(X, Y - 34 * S, 38 * S, 16 * S, CATC, INKC, 2.5 * S)
    for j in range(3): p.line([(X + (-14 + j * 12) * S, Y - 48 * S), (X + (-10 + j * 12) * S, Y - 36 * S)], CATD, 2.5 * S)
    tx = X - f * 36 * S; p.line([(tx, Y - 38 * S), (tx + 18 * S, Y - 70 * S + math.sin(tt * 4) * 8 * S), (tx + 6 * S, Y - 88 * S)], INKC, 6 * S)
    p.line([(tx, Y - 38 * S), (tx + 18 * S, Y - 70 * S + math.sin(tt * 4) * 8 * S), (tx + 6 * S, Y - 88 * S)], CATC, 3.5 * S)
    hx, hy = X + f * 40 * S, Y - 50 * S
    for side in (-1, 1): p.poly([(hx + side * 6 * S, hy - 14 * S), (hx + side * 18 * S, hy - 12 * S), (hx + side * 13 * S, hy - 34 * S)], CATC, INKC, 2 * S)
    p.ell(hx, hy, 21 * S, 18 * S, CATC, INKC, 2.5 * S)
    for ox in (-8, 6): p.ell(hx + ox * S, hy - 3 * S, 4 * S, 5 * S, (40, 160, 80, 255), INKC, 1.2 * S)
    p.ell(hx - 1 * S, hy + 6 * S, 3 * S, 2 * S, (230, 110, 120, 255), None)
    p.line([(hx - 16 * S, hy + 14 * S), (hx + 14 * S, hy + 14 * S)], (200, 40, 50, 255), 3 * S)     # red collar
    p.ell(hx, hy + 19 * S, 5 * S, 5 * S, (250, 210, 60, 255), INKC, 1.2 * S)                     # the little bell

# ---------------- cast ----------------
def cast(tt):
    C = []  # who, x, y, s, look, arms, held, walk, sit, back, expr
    night1 = HK <= tt < EMPTY[1]
    if night1 and tt >= DOPEN1[0] + 0.3:
        C.append(("nana", *NANA_D, 1, "hold", "lantern", None, 0, False, "scared"))
    if FLOUR_T[0] <= tt < DOWN[1] + 0.2 or (TIE[0] <= tt < UP[1]):
        e = "smug" if tt < T("Z1") else "angry"
        C.append(("zalata", *ZAL_FLOUR, 1 if tt < TIE[0] else 1, "hold", None, None, 0, False, e))
    if DOWN[0] <= tt < UP[1]:
        if tt < DOWN[1]:
            u = ease(kk(tt, *DOWN)); x, y, s = lerp(1150, SH_TIE[0], u), lerp(560, SH_TIE[1], u), lerp(0.9, SH_TIE[2], u)
            C.append(("shatta", x, y, s, -1, "hold", None, tt * 9, 0, False, "happy"))
        elif tt < UP[0]:
            C.append(("shatta", *SH_TIE, -1, "point" if tt < TIE[0] + 1.6 else "hold", None, None, 0, False, "happy"))
        else:
            u = ease(kk(tt, *UP)); C.append(("shatta", lerp(SH_TIE[0], 1150, u), lerp(SH_TIE[1], 520, u), lerp(SH_TIE[2], 0.85, u), 0, "down", None, tt * 9, 0, True, "happy"))
    if tt >= FLOUR_T[0]:
        awake = tt >= WAKE
        C.append(("bondo2", *BD_CHAIR, -1, "hold" if not awake else ("up" if tt < WAKE + 1.2 else "hold"), "ladle", None, 1, False,
                  (("neutral" if tt < T("B1") else "angry") if tt < SNORE else "sleepy") if not awake else ("shock" if tt < WAKE + 1.6 else "neutral")))
    if tt >= DOPEN2[0] + 0.25:
        C.append(("nana", *NANA_D, 1, "hold", "lantern", None, 0, False, "scared"))
    if tt >= RUN[0]:
        u = ease(kk(tt, *RUN)); C.append(("tota", lerp(1150, TOTA_IN[0], u), lerp(560, TOTA_IN[1], u), lerp(0.85, TOTA_IN[2], u), -1, "scared", None, tt * 10 if u < 1 else None, 0, False, "shock"))
        u2 = ease(kk(tt, RUN[0] + 0.35, RUN[1] + 0.3))
        C.append(("zalata", lerp(1120, ZAL_IN[0], u2), lerp(540, ZAL_IN[1], u2), lerp(0.85, ZAL_IN[2], u2), -1, "hold", "torch", tt * 10 if u2 < 1 else None, 0, False,
                  "smug" if tt >= KNOW else ("shock" if tt < T("Z2") else "flat")))
    if tt >= STR_PAN[0] - 0.3:
        u = ease(kk(tt, STR_PAN[1] - 0.3, STR_PAN[1] + 0.9))
        C.append(("shatta", lerp(1150, SH_IN[0], u), lerp(560, SH_IN[1], u), lerp(0.85, SH_IN[2], u), -1, "hold", None, tt * 9 if u < 1 else None, 0, False,
                  "sleepy" if tt < T("S2") else ("scared" if tt < T("S2") + DUR["S2"] else "flat")))
    return C

def person(lay, cam, who, x, y, s, tt, expr, look=0, arms="down", held=None, walk=None, sit=0, back=False):
    k, lt = line_at(tt); talking = k is not None and WHO.get(k) == who
    if talking: expr = expr_of(k, lt)
    mouth = float(ENV[k][min(int(lt * FPS) + 2, len(ENV[k]) - 1)]) if talking else 0.0
    blink = ((tt + len(who) * 0.37) % 3.6) < 0.11 and expr not in ("shock", "sleepy")
    X, Y_ = W2S(cam, x, y); S = s * cam[2]
    if back: draw_back(P(lay), who, X, Y_, S, tt, walk, arms, held); return
    lean = 0.0 if talking else math.sin(tt * 1.7 + len(who)) * 0.04
    if who == "bondo2" and expr == "sleepy": lean = math.sin(tt * 1.2) * 0.12
    draw_char(P(lay), who, X, Y_, S, expr, mouth, look, blink, arms, tt, held, lean, walk, sit=sit)
    sc = S * CH[who]["scale"]; sh_ = Y_ - 134 * sc
    if who == "zalata" and FLOUR_T[0] <= tt < DOWN[0]: flour_bag(P(lay), cam, tt, X + 46 * sc, sh_ + 30 * sc)
    if who == "shatta" and DOWN[0] <= tt < UP[1] and not back:
        if tt < TIE[0] + 1.6: kite(P(lay), cam, X - 95 * sc, sh_ + 95 * sc, sc * 0.8)
        spool(P(lay), cam, X + (84 if arms == "point" else 46) * sc, sh_ + (-6 if arms == "point" else 30) * sc, sc)
    if who == "shatta" and tt >= STR_PAN[0]: spool(P(lay), cam, X + 46 * sc, sh_ + 30 * sc, sc, cut=True)

def light(fr, cam, tt, sh):
    """night: dark ambient + Nana's lantern + Zalata's torch cone; evening: the wall lamp"""
    Wd, Hd = fr.size; z = cam[2]
    if not sh.get("night"): return fr
    m = Image.new("L", (Wd // 4, Hd // 4), 92 if tt < DARK[0] or tt >= DOPEN2[0] else 52); d = ImageDraw.Draw(m)
    def glow(wx, wy, r, a):
        q = W2S(cam, wx, wy); x, y = q[0] / 4, q[1] / 4; rr = r * z / 4
        for i in range(8, 0, -1): d.ellipse([x - rr * i / 8, y - rr * i / 8, x + rr * i / 8, y + rr * i / 8], fill=int(min(255, 70 + a * (1 - i / 9))))
    glow(*LAMP, 260, 60)
    if door_open(tt) > 0.2: glow(NANA_D[0] + 60, NANA_D[1] - 260, 520, 170)
    if sh.get("torch") or sh.get("torchpan") or tt >= T("Z2") - 0.2:
        tgt = sh.get("torch") or (lerp(BELL[0], NEWEL[0], ease(kk(tt, *STR_PAN))), lerp(BELL[1], NEWEL[1], ease(kk(tt, *STR_PAN)))) if sh.get("torchpan") else sh.get("torch")
        if tgt: glow(tgt[0], tgt[1], 190, 230)
    m = m.resize((Wd, Hd), Image.BILINEAR).filter(ImageFilter.GaussianBlur(6))
    lm = Image.merge("RGB", (m, m, m.point(lambda v: min(255, int(v * 1.12)))))
    return ImageEnhance.Brightness(ImageChops.multiply(fr, lm)).enhance(2.6)

def scene(tt, sh, cam, size):
    Wd, Hd = size; x0, y0, z = cam
    src = STN if sh.get("night") else STE
    img = src.resize((int(Wd * SS), int(Hd * SS)), Image.BICUBIC, box=(x0, y0, x0 + Wd / z, y0 + Hd / z))
    if z > 2.5: img = img.filter(ImageFilter.GaussianBlur(min(2.0, (z - 2.4) * 1.0)))
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); p = P(lay)
    draw_door(p, cam, tt); draw_bell(p, cam, tt); draw_flour(p, cam, tt)
    C = [] if (sh.get("torch") or sh.get("torchpan")) else [c for c in cast(tt) if not (sh.get("pov") and c[0] == "nana")]
    if any(c[0] == "bondo2" for c in C): chair(p, cam)
    draw_cat(p, cam, tt); draw_string(p, cam, tt)                                              # string BEHIND the people
    for who, x, y, s, look, arms, held, walk, sit, back, e in sorted(C, key=lambda c: c[3]):
        person(lay, cam, who, x, y, s, tt, e, look, arms, held, walk, sit, back)
    lay = tint_layer(lay, (190, 200, 240) if sh.get("night") else (255, 232, 200))
    img.paste(lay, (0, 0), lay)
    fr = img.resize((Wd, Hd), Image.LANCZOS)
    fr = light(fr, cam, tt, sh)
    d = ImageDraw.Draw(fr, "RGBA")
    if GLINT[0] <= tt < GLINT[1]:                                                                 # two tiny eye glints by the newel in the dark
        q = W2S(cam, NEWEL[0] + 60, FLOOR - 52); a = int(255 * math.sin(kk(tt, *GLINT) * math.pi)); r = 4 * z
        for ox in (-9, 9): d.ellipse([q[0] + ox * z - r, q[1] - r * 0.7, q[0] + ox * z + r, q[1] + r * 0.7], fill=(200, 255, 140, a))
    if SNORE - 0.3 <= tt < WAKE:                                                                  # «z z z» over the sleeping doorman
        q = W2S(cam, BD_CHAIR[0] + 30, BD_CHAIR[1] - 330)
        for i in range(3):
            u = ((tt * 0.5) + i / 3) % 1.0; al = int(255 * min(1, u * 4) * (1 - u))
            lzt(fr, q[0] + u * 40 * z, q[1] - u * 90 * z, "z", int((24 + i * 8) * z * 0.9), (220, 230, 255), alpha=al)
    if sh.get("pov"):                                                                             # Nana's lantern POV: warm pool, nobody
        u = kk(tt, *EMPTY); q = (Wd * (0.35 + 0.3 * u), Hd * 0.72)
        L = Image.new("RGBA", fr.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(L)
        for i in range(10, 0, -1): dl.ellipse([q[0] - 40 * i, q[1] - 22 * i, q[0] + 40 * i, q[1] + 22 * i], fill=(255, 200, 110, 6))
        fr.paste(L, (0, 0), L)
    return fr

# ---------------- clock insert, answer, cards ----------------
def clock_ins(tt, sh, cam, size):
    fr = scene(tt, sh, cam, size); d = ImageDraw.Draw(fr, "RGBA"); z = cam[2]
    c = W2S(cam, CLOCK[0], CLOCK[1]); R = CLOCK[2] * z * 0.86
    d.ellipse([c[0] - R, c[1] - R, c[0] + R, c[1] + R], fill=(214, 204, 176, 255) if not sh.get("night") else (120, 118, 112, 255))
    for i in range(12):
        a = math.radians(i * 30 - 90); d.line([(c[0] + math.cos(a) * R * 0.82, c[1] + math.sin(a) * R * 0.82), (c[0] + math.cos(a) * R * 0.93, c[1] + math.sin(a) * R * 0.93)], fill=(30, 26, 22, 255), width=max(2, int(3 * z)))
    win = CLK1 if tt < CLK2[0] else CLK2
    m = lerp(-1.6 if win == CLK1 else -1.0, 0.0, ease(kk(tt, *win)))                              # minutes before 3:00
    am = math.radians(m * 6 - 90); ah = math.radians(90 + m * 0.5 - 90)
    d.line([c, (c[0] + math.cos(ah) * R * 0.5, c[1] + math.sin(ah) * R * 0.5)], fill=(20, 16, 14, 255), width=max(3, int(7 * z)))
    d.line([c, (c[0] + math.cos(am) * R * 0.78, c[1] + math.sin(am) * R * 0.78)], fill=(20, 16, 14, 255), width=max(2, int(4 * z)))
    d.ellipse([c[0] - 6 * z, c[1] - 6 * z, c[0] + 6 * z, c[1] + 6 * z], fill=(20, 16, 14, 255))
    return fr
def ans(tt, Wd, Hd):
    u = kk(tt, 0.2, ANS_END); fr = C16[min(len(C16) - 1, int(u * (len(C16) - 1)))]
    if Wd < Hd:
        cw = 1080 * 9 / 16 * 1920 / 1920; ox = 420; fr = fr.crop((int(ox), 0, int(ox + 608), 1080)).resize((Wd, Hd), Image.LANCZOS); sx = Hd / 1080; offx = ox
    else: fr = fr.resize((Wd, Hd), Image.LANCZOS); sx = Wd / 1920; offx = 0
    d = ImageDraw.Draw(fr, "RGBA")
    if tt > 1.4:
        r = 120 * sx * popk(tt, 1.4); cx_, cy_ = (735 - offx) * sx, 190 * sx
        d.ellipse([cx_ - r, cy_ - r * 0.8, cx_ + r, cy_ + r * 0.8], outline=(255, 214, 60), width=10)
    vert = Hd > Wd; by = Hd * (0.07 if vert else 0.08); bh = 120 if vert else 100
    d.rectangle([0, by - bh / 2, Wd, by + bh / 2], fill=(30, 120, 60, 255)); lzt(fr, Wd / 2, by, "حل القضية ١٦: البواب", 78 if vert else 70, (255, 255, 255), (10, 40, 20))
    return fr
def card(tt, sh, Wd, Hd):
    k = kk(tt, sh["start"], sh["start"] + 0.35) * (1 - kk(tt, sh["end"] - 0.3, sh["end"]))
    fr = Image.new("RGB", (Wd, Hd), (8, 8, 12)); a = int(255 * k)
    lzt(fr, Wd / 2, Hd / 2 - 50, sh["l1"], 96 if Wd > Hd else 110, (235, 235, 245), alpha=a)
    lzt(fr, Wd / 2, Hd / 2 + 70, sh["l2"], 64 if Wd > Hd else 78, (255, 214, 90), alpha=a)
    return fr
def q_card(tt, sh, Wd, Hd):
    vert = Hd > Wd; fr = Image.new("RGB", (Wd, Hd), (14, 16, 34)); d = ImageDraw.Draw(fr, "RGBA")
    for i in range(18):
        a0 = math.radians(i * 20 + tt * 6); b = a0 + math.radians(9); R = 3000
        d.polygon([(Wd / 2, Hd * 0.5), (Wd / 2 + R * math.cos(a0), Hd * 0.5 + R * math.sin(a0)), (Wd / 2 + R * math.cos(b), Hd * 0.5 + R * math.sin(b))], fill=(24, 28, 56))
    g = 1.25 if vert else 1.0; cy = Hd * (0.2 if vert else 0.2)
    d.rounded_rectangle([Wd / 2 - 190 * g, cy - 150 * g, Wd / 2 + 190 * g, cy - 70 * g], 30, fill=(200, 30, 40, 240))
    lzt(fr, Wd / 2, cy - 110 * g, "قضية ١٧", int(56 * g), (255, 255, 255), stroke=False)
    lzt(fr, Wd / 2, cy + 20 * g, "مين اللي بيرن الجرس؟", int((80 if vert else 110) * g * popk(tt, sh["start"] + 0.05, 0.3)), (255, 214, 90))
    # the bell button, big, ringing
    bx, by = Wd / 2, Hd * (0.52 if vert else 0.56); R = 120 * g; sh_ = math.sin(tt * 30) * 6 * g if (tt - sh["start"]) % 1.2 < 0.3 else 0
    d.rounded_rectangle([bx - R * 0.8 + sh_, by - R * 1.1, bx + R * 0.8 + sh_, by + R * 1.1], int(30 * g), fill=(175, 140, 70, 255), outline=(25, 20, 18, 255), width=8)
    d.ellipse([bx - R * 0.45 + sh_, by - R * 0.45, bx + R * 0.45 + sh_, by + R * 0.45], fill=(245, 240, 225, 255), outline=(25, 20, 18, 255), width=6)
    lzt(fr, Wd / 2, Hd * (0.84 if vert else 0.86), "لو عرفت… اكتب في التعليقات", int(70 * g * popk(tt, sh["start"] + 0.5)), (255, 255, 255))
    return fr
def lzt(img, x, y, s, size, fill, outer=(45, 12, 8), alpha=255, stroke=True):
    if size < 4: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = ImageFont.truetype(LZ, size)
    kw = dict(font=f, anchor="mm", direction="rtl", language="ar")
    if stroke: d.text((x, y), s, fill=outer + (alpha,), stroke_width=max(3, size // 9), stroke_fill=outer + (alpha,), **kw)
    d.text((x, y), s, fill=fill + (alpha,), **kw)
    img.paste(lay, (0, 0), lay)
def popk(tt, t0, d=0.22):
    u = kk(tt, t0, t0 + d); return 0 if u <= 0 else (1 + 0.25 * math.sin(u * math.pi)) if u < 1 else 1
def tag(fr, Wd, Hd, tt):
    if tt < ANS_END or shot_at(tt)["set"] in ("q", "card"): return
    d = ImageDraw.Draw(fr, "RGBA"); vert = Hd > Wd; x, y = (Wd / 2, 110) if vert else (Wd - 150, 60)
    d.rounded_rectangle([x - 110, y - 32, x + 110, y + 32], 26, fill=(200, 30, 40, 220)); lzt(fr, x, y, "قضية ١٧", 42, (255, 255, 255), stroke=False)
def hook_text(fr, tt, Wd, Hd):
    a, b = RING1 - 0.1, EMPTY[0]
    if not (a <= tt < b): return
    vert = Hd > Wd; al = int(255 * min(1, (b - tt) / 0.3))
    lzt(fr, Wd / 2, Hd * (0.2 if vert else 0.16), "جرس الساعة ٣!", int((120 if vert else 100) * popk(tt, a, 0.3)), (255, 214, 90), alpha=al)

def vcam(sh, tt):
    c0, c1 = sh["v"]; k = ease((tt - sh["start"]) / max(0.01, sh["end"] - sh["start"]), sh.get("ease"))
    cx, cy, z = [a + (b - a) * k for a, b in zip(c0, c1)]; z = max(z, 1920 / 1080)
    shake = 0
    for st, amp in shakes:
        if 0 <= tt - st < 0.45: shake = max(shake, amp * (1 - (tt - st) / 0.45))
    cw, ch = 1080 / z, 1920 / z
    x0 = min(max(cx - cw / 2 + math.sin(tt * 0.9) * 3, 0), 1920 - cw); y0 = min(max(cy - ch / 2 + math.sin(tt * 1.3) * 2, 0), 1080 - ch)
    if shake: x0 = min(max(x0 + rng.normal(0, shake / z), 0), 1920 - cw); y0 = min(max(y0 + rng.normal(0, shake / z), 0), 1080 - ch)
    return x0, y0, z

def compose(tt, Wd, Hd):
    sh = shot_at(tt); vert = Hd > Wd
    if sh["set"] == "ans": return ans(tt, Wd, Hd)
    if sh["set"] == "q": return q_card(tt, sh, Wd, Hd)
    if sh["set"] == "card": return card(tt, sh, Wd, Hd)
    cam = vcam(sh, tt) if vert else cam_at(sh, tt)
    fr = clock_ins(tt, sh, cam, (Wd, Hd)) if sh["set"] == "clock" else scene(tt, sh, cam, (Wd, Hd))
    hook_text(fr, tt, Wd, Hd); tag(fr, Wd, Hd, tt)
    return fr
def frame(tt): return finish(compose(tt, W, H), tt)
def subtitle(img, tt):
    if shot_at(tt)["set"] not in ("q", "card"): k, lt = line_at(tt); VN.sub_v(img, k, lt, CHV, WHO.get(k) if k else None, cy=H - 80, size=60)
VIGV = VIG.resize((1080, 1920))
def vertical(_base, tt):
    sh = shot_at(tt); fr = compose(tt, 1080, 1920)
    if sh["set"] in ("q", "card"): return fr
    if sh["set"] != "ans": fr = ImageChops.multiply(fr, VIGV)
    k, lt = line_at(tt); VN.sub_v(fr, k, lt, CHV, WHO.get(k) if k else None, cy=1560, size=74)
    return fr

# ---------------- audio ----------------
def tone(f, dur, amp, decay=3.0):
    d_ = np.arange(int(SR * dur)) / SR; return (np.sin(2 * np.pi * f * d_) * np.exp(-d_ * decay) * amp).astype(np.float32)
def jingle(amp=0.08, seed=1):
    r = np.random.default_rng(seed); out = np.zeros(int(SR * 0.7), np.float32)
    for j in range(7):
        st = int(SR * (j * 0.08 + r.uniform(0, 0.03))); f = r.uniform(4200, 6200); x = tone(f, 0.18, amp * r.uniform(0.6, 1), 22); x[:int(SR * 0.12)] += tone(f * 1.5, 0.12, amp * 0.4, 30)
        out[st:st + len(x)] += x[:len(out) - st]
    return out
def dingdong(amp=0.35):
    a1 = tone(659, 0.55, amp, 3.2); a1[:int(SR * 0.4)] += tone(1318, 0.4, amp * 0.25, 6)
    a2 = tone(523, 0.9, amp, 2.6); a2[:int(SR * 0.6)] += tone(1046, 0.6, amp * 0.25, 5)
    return np.concatenate([a1, a2]).astype(np.float32)
SFXF = {n: load_audio(ROOT + f"/trend/01/sfx/{n}.mp3") for n in ("whoosh", "stinger", "gasp")}
CREAK = load_audio(ROOT + "/s2e2/sfx/creak.mp3"); SNOREF = load_audio(ROOT + "/s2e2/sfx/snore.mp3"); STEPS = load_audio(ROOT + "/s1e10/sfx/footsteps.mp3")
LAUGHF = load_audio(ROOT + "/kaddab/07/audio/LAUGH.mp3")
def build_audio(path="mix.wav"):
    n = int(TOTAL * SR) + SR * 3; buf = np.zeros(n, dtype=np.float32); r = np.random.default_rng(17)
    dr = np.arange(int(TOTAL * SR)) / SR                                                         # low mystery bed
    mix_into(buf, ((np.sin(2 * np.pi * 55 * dr) * 0.03 + np.sin(2 * np.pi * 82.5 * dr) * 0.014) * (1 + 0.3 * np.sin(2 * np.pi * 0.4 * dr))).astype(np.float32), 0.0, 1.0)
    for k_, f in enumerate((523, 659, 784)): mix_into(buf, tone(f, 0.4, 0.12, 7), 0.05 + k_ * 0.08, 1.0)              # answer chime
    for win in (CLK1, CLK2):
        for j in range(int((win[1] - win[0]) / 0.5) + 1): mix_into(buf, tone(1800, 0.04, 0.10, 60), win[0] + j * 0.5, 1.0)   # clock ticks
    mix_into(buf, jingle(0.05, 1), JING1, 1.0); mix_into(buf, jingle(0.06, 2), JING2, 1.0); mix_into(buf, jingle(0.07, 3), CAT[0] + 0.5, 1.0)
    mix_into(buf, jingle(0.05, 4), CAT[0] + 2.2, 1.0)
    mix_into(buf, dingdong(0.35), RING1, 1.0); mix_into(buf, dingdong(0.4), RING2, 1.0); mix_into(buf, SFXF["stinger"] * 0.3, RING2 + 0.1, 1.0)
    mix_into(buf, CREAK * 0.5, DOPEN1[0], 1.0); mix_into(buf, CREAK * 0.5, DOPEN2[0], 1.0)
    for j in range(int((FLOUR_T[1] - FLOUR_T[0] - 0.5) / 0.12)): mix_into(buf, lowpass(r.normal(0, 1, int(SR * 0.1)).astype(np.float32), 3000) * 0.02, FLOUR_T[0] + 0.3 + j * 0.12, 1.0)
    for a_, b_ in (DOWN, UP, RUN): mix_into(buf, STEPS[:int(SR * (b_ - a_))] * 0.4, a_, 1.0)
    mix_into(buf, SNOREF[:int(SR * (RING2 - SNORE - 0.5))] * 0.35, SNORE, 1.0)
    mix_into(buf, SFXF["stinger"] * 0.2, INS_BELL[0] + DUR["Z4"] * 0.6, 1.0)
    mix_into(buf, LAUGHF * 0.25, LAUGH_T, 1.0)                                                         # audience laugh SOUND (rule 9)
    for k_, f in enumerate((784, 988, 1175, 1568)): mix_into(buf, tone(f, 0.4, 0.13, 6), shots[-1]["start"] + k_ * 0.09, 1.0)
    for s_ in shots:
        if s_.get("tin") in ("whip", "whipl"): mix_into(buf, SFXF["whoosh"] * 0.12, s_["start"] - 0.1, 1.0)
    for st_, k in lines:
        a = AUD[k]; v = a / max(1e-6, np.percentile(np.abs(a), 99.5)) * 0.8; mix_into(buf, v, st_, 1.0)
    write_wav(buf[:int(TOTAL * SR)], path)

def make_covers():
    def comp(Wd, Hd, vert):
        sh = dict(set="st", start=DARK[0], end=DARK[1], c0=(560, 600, 1.35), c1=(560, 600, 1.35), v=((480, 640, 2.0), (480, 640, 2.0)), night=True)
        tt = DOPEN2[0] + 0.8
        cam = vcam(sh, tt) if vert else cam_at(sh, tt); fr = scene(tt, sh, cam, (Wd, Hd)); d = ImageDraw.Draw(fr, "RGBA")
        if vert:
            d.rectangle([0, Hd * 0.70, Wd, Hd * 0.9], fill=(10, 6, 4, 190))
            lzt(fr, Wd / 2, Hd * 0.75, "مين بيرن الجرس", 130, (255, 255, 255)); lzt(fr, Wd / 2, Hd * 0.84, "الساعة ٣؟!", 170, (255, 214, 60)); bx, by = Wd / 2, 140
        else:
            d.rectangle([0, Hd * 0.78, Wd, Hd * 0.97], fill=(10, 6, 4, 190)); lzt(fr, Wd * 0.5, Hd * 0.875, "مين بيرن الجرس الساعة ٣؟!", 130, (255, 214, 60)); bx, by = 1620, 150
        d = ImageDraw.Draw(fr, "RGBA"); d.rounded_rectangle([bx - 150, by - 46, bx + 150, by + 46], 34, fill=(200, 30, 40, 240))
        lzt(fr, bx, by, "قضية ١٧", 46, (255, 255, 255), stroke=False)
        return fr
    os.makedirs(ROOT + "/publish/thumbs", exist_ok=True)
    comp(1080, 1920, True).save(ROOT + "/publish/thumbs/kaddab_e17_cover.jpg", quality=92)
    comp(1920, 1080, False).resize((1280, 720), Image.LANCZOS).save(ROOT + "/publish/thumbs/kaddab_e17_yt.jpg", quality=92)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    if sys.argv[1:2] == ["stills"]: render(None, None, [float(v) for v in sys.argv[2:]])
    elif sys.argv[1:2] == ["times"]:
        for s_ in shots: print(s_["set"], round(s_["start"], 2), round(s_["end"], 2))
        for st, k in lines: print(k, round(st, 2), round(DUR[k], 2))
    elif sys.argv[1:2] == ["part"]:
        i, n = int(sys.argv[2]), int(sys.argv[3]); a = round(TOTAL * i / n * FPS) / FPS; b = round(TOTAL * (i + 1) / n * FPS) / FPS
        render(f"h_{i}.mp4", f"v_{i}.mp4", None, a, b)
    elif sys.argv[1:2] == ["audio"]: build_audio()
    elif sys.argv[1:2] == ["cover"]: make_covers()
