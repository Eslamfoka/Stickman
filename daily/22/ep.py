# «يوميات بندق وعزيزة» — «المية» (daily/22, 29/11) — the owner's own story & staging notes (15:22/15:25):
# ONE continuous chain of action from waking to coming back: asleep on the sofa → noise outside → he wakes, gets up,
# walks to the door (back to camera), opens it, goes out → lobby (comes in from his room, crosses to the stairs) →
# climbs (back to camera) → next floor: Shatta, Zalata, Tota and Sawsan (live) are there → «فيه إيه؟» / «الحق يا عم
# البواب! المية مسممة!» → he turns and goes back down → lobby → his door → room: «فيه إيه يا راجل؟» → he hands her
# a glass: «مفيش حاجة… خدي اشربي مية ونامي.» → she looks at the glass → audience laugh (sound only) → end card.
import sys; sys.path.insert(0, next(str(p / "s1e1") for p in __import__("pathlib").Path(__file__).resolve().parents if (p / "s1e1" / "paths.py").is_file())); from paths import ROOT, DELIVERY
exec(open(ROOT + "/trend/01/kit.py", encoding="utf-8").read())
from PIL import ImageFont
os.chdir(ROOT + "/daily/22")
SERIES = "يوميات شطة وزلطة"; EPT = "المية"
LZ = ROOT + "/brand/fonts/Lalezar-Regular.ttf"
SFXF = {n: load_audio(f"sfx/{n}.mp3") for n in ("whoosh", "gasp", "crowd")}
KEYS = ["L1_bawwab", "L2_tota", "L3_aziza", "L4_bawwab", "GROUP"]
SUB = {"L1_bawwab": "فيه إيه؟", "L2_tota": "الحق يا عم البواب! المية مسممة!", "L3_aziza": "فيه إيه يا راجل؟",
       "L4_bawwab": "مفيش حاجة… خدي اشربي مية ونامي.", "GROUP": ""}
CHUNKS = {"L1_bawwab": [(0.0, "فيه إيه؟", "إيه")], "L2_tota": [(0.0, "الحق يا عم البواب!", "الحق"), (1.25, "المية مسممة!", "مسممة")],
          "L3_aziza": [(0.0, "فيه إيه يا راجل؟", "إيه")],
          "L4_bawwab": [(0.0, "مفيش حاجة…", "مفيش"), (1.6, "خدي اشربي مية ونامي.", "اشربي مية")]}
WHO = {"L1_bawwab": "bondo2", "L2_tota": "tota", "L3_aziza": "aziza", "L4_bawwab": "bondo2", "GROUP": "-"}
NAME = {"bondo2": ("بندق", (230, 170, 110)), "aziza": ("عزيزة", (255, 110, 170)), "tota": ("توتة", (255, 150, 200))}
EXPR = {"L1_bawwab": "sleepy", "L2_tota": "scared", "L3_aziza": "sleepy", "L4_bawwab": "happy", "GROUP": "laugh"}
load_lines(KEYS)
def tinted(img, lvl=1.0, tint=(255, 255, 255)):
    return ImageChops.multiply(ImageEnhance.Brightness(img).enhance(lvl), Image.new("RGB", img.size, tint))
BG = {"room": tinted(_ld(ROOT + "/daily/bg/bandaq_room.png"), 0.5, (150, 170, 235)),
      "lobby": tinted(_ld(ROOT + "/s1e10/bg/morning.png"), 0.95, (140, 158, 225)),
      "stairs": tinted(_ld(ROOT + "/s1e1/bg/stairs_1080.png"), 1.25, (190, 200, 240))}
CTINT = {"room": (175, 190, 240), "lobby": (200, 210, 245), "stairs": (225, 225, 245)}
def W2S(cam, x, y): x0, y0, z = cam; return (x - x0) * z, (y - y0) * z

# ---- fixed geometry (1920×1080 world of each canonical picture)
DOOR = (187, 208, 422, 752); SOFA = (560, 1370, 800); RFEET = 1060          # room (daily/19)
AZS = (840, 800, 1.8); BDS = (1150, 800, 1.8)                               # seated on the sofa
DOORF = (300, 752, 1.0)                                                      # feet in the doorway
TABLE = (1470, 1060)                                                         # little side table with the jug + glass
LSTB = (1330, 905, 1.65)                                                     # lobby: foot of the stairs
GROUPF = {"sawsan": (430, 1045, 1.9), "tota": (720, 1050, 1.9), "shatta": (1360, 1045, 1.9), "zalata": (1600, 1045, 1.9)}
BMID = (1010, 1060, 1.95)                                                    # where he stops among them

# ---------------- timeline ----------------
lines.clear(); shots.clear(); sfx.clear(); shakes.clear()
C_ = lambda cx, cy, z: (cx, cy, z)
WAKE = 1.6; STAND = 2.3; TODOOR = (2.5, 5.2); DOPEN = (4.3, 4.8); DCLOSE = (5.6, 6.0)
shot("room", 0.0, STAND, C_(980, 560, 1.15), C_(1000, 600, 1.35), v=(C_(1000, 640, 2.2), C_(1060, 660, 2.4)))
shot("room", STAND, 6.1, C_(900, 560, 1.15), C_(640, 560, 1.25), v=(C_(980, 700, 1.95), C_(420, 640, 2.1)))
LIN = (6.1, 8.9)                                                    # lobby: in from the right edge, across to the stairs
shot("lobby", 6.1, 8.9, C_(1450, 620, 1.3), C_(1320, 600, 1.4), tin="whip", v=(C_(1760, 640, 1.9), C_(1360, 620, 2.0)))
CLIMB = (8.9, 10.6)                                                 # up the flight, back to camera
shot("stairs", 8.9, 10.6, C_(1150, 600, 1.1), C_(1150, 560, 1.2), v=(C_(1150, 760, 1.9), C_(1150, 560, 2.0)))
ARRIVE = (10.6, 11.5)                                               # next floor: rises into the group, turns to them
shot("stairs", 10.6, 11.9, C_(1000, 640, 1.15), C_(1000, 640, 1.2), tin="whip", v=(C_(1010, 700, 1.95), C_(1010, 700, 2.0)))
t = say(12.0, "L1_bawwab") + 0.1
shot("stairs", 11.9, t, C_(1010, 690, 2.3), C_(1010, 690, 2.45), tin="zoom", v=(C_(1010, 760, 2.4), C_(1010, 760, 2.55)))
s = t; t = say(t + 0.05, "L2_tota") + 0.1
shot("stairs", s, t, C_(640, 720, 2.0), C_(600, 720, 2.15), tin="whipl", v=(C_(690, 800, 2.3), C_(690, 800, 2.45)))
shakes.append((T("L2_tota") + 1.25, 8))
STARE = (t, t + 0.9)                                                # blank stare… then he just turns and leaves
shot("stairs", t, t + 0.9, C_(1010, 690, 2.6), C_(1010, 690, 2.7), tin="whip", v=(C_(1010, 760, 2.6), C_(1010, 760, 2.7)))
t += 0.9; LEAVE = (t, t + 1.5)
shot("stairs", t, t + 1.5, C_(1000, 640, 1.15), C_(1000, 660, 1.2), v=(C_(1000, 700, 1.95), C_(1000, 720, 2.0)))
t += 1.5; DOWN = (t, t + 1.7)                                      # down the flight toward camera
shot("stairs", t, t + 1.7, C_(1150, 560, 1.2), C_(1150, 620, 1.1), tin="whip", v=(C_(1150, 560, 2.0), C_(1150, 780, 1.9)))
t += 1.7; LOUT = (t, t + 2.3)                                      # lobby: from the stairs back to his door (right edge)
shot("lobby", t, t + 2.3, C_(1320, 600, 1.4), C_(1480, 620, 1.3), tin="whip", v=(C_(1360, 620, 2.0), C_(1760, 640, 1.9)))
t += 2.3; RIN = (t, t + 2.4); ROPEN = (t, t + 0.4); RCLOSE = (t + 1.6, t + 2.0)
shot("room", t, t + 2.4, C_(640, 560, 1.25), C_(900, 580, 1.2), tin="whip", v=(C_(420, 640, 2.1), C_(900, 690, 2.0)))
t += 2.4; WAKE2 = t
s = t; t = say(t + 0.25, "L3_aziza") + 0.15
shot("room", s, t, C_(860, 640, 2.3), C_(860, 650, 2.45), tin="zoom", v=(C_(860, 680, 2.5), C_(860, 690, 2.6)))
GLASS = t; s = t; t = say(t + 0.55, "L4_bawwab") + 0.15             # he fetches the glass from the side table
shot("room", s, t, C_(1080, 600, 1.55), C_(1040, 620, 1.75), v=(C_(1150, 700, 2.2), C_(1060, 700, 2.4)))
LOOK = t; shot("room", t, t + 1.3, C_(860, 640, 2.7), C_(860, 650, 2.9), ease="crash", tin="whipl", v=(C_(870, 680, 2.8), C_(870, 690, 3.0)))
t += 1.3; LAUGH = t - 0.2; say(LAUGH, "GROUP"); LU = min(2.8, DUR["GROUP"])
shot("room", t, LAUGH + LU, C_(980, 620, 1.6), C_(980, 620, 1.5), tin="zoom", v=(C_(980, 700, 2.1), C_(980, 700, 2.0)))
t = LAUGH + LU
shot("end", t, t + 2.6, None, v=None); t += 2.6
TOTAL = t

def kk2(tt, a, b): return max(0.0, min(1.0, (tt - a) / max(1e-6, b - a)))
def popk(tt, t0, d=0.22):
    u = kk(tt, t0, t0 + d); return 0 if u <= 0 else (1 + 0.25 * math.sin(u * math.pi)) if u < 1 else 1
def lp3(a, b, u): return tuple(lerp(x, y, u) for x, y in zip(a, b))

# ---------------- cast per set ----------------
# entries: who, x, y, s, look, arms, held, walk, sit, back, expr
def cast(set_, tt):
    C = []
    if set_ == "room":
        # Aziza asleep on the sofa (left seat) until WAKE2, then sits up
        if tt < WAKE2: C.append(("aziza", *AZS, 1, "down", None, None, 1, False, "sleepy"))
        else:
            e = "sleepy" if tt < LOOK else "flat"
            C.append(("aziza", *AZS, 1, "hips" if tt < LOOK else "down", None, None, 1, False, e))
        # Bandaq
        if tt < STAND:
            C.append(("bondo2", *BDS, -1, "down", None, None, -1, False, "sleepy" if tt < WAKE else "shock"))
        elif tt < RIN[0]:
            u = ease(kk(tt, *TODOOR)); x, y, s = lp3((BDS[0], RFEET - 20, 2.15), DOORF, u)
            if tt < TODOOR[0]: C.append(("bondo2", BDS[0], RFEET - 20, 2.15, -1, "down", None, None, 0, False, "flat"))
            elif tt < DCLOSE[0] - 0.4: C.append(("bondo2", x, y, s, -1, "down", None, tt * 9 if u < 1 else None, 0, True, "flat"))
        else:
            u = ease(kk(tt, RIN[0] + 0.3, RIN[1])); x, y, s = lp3(DOORF, (1250, RFEET - 10, 2.2), u)
            walk = tt * 9 if 0 < u < 1 else None
            arms, held, look = "down", None, -1
            if tt >= GLASS:                                         # to the side table, takes the glass, holds it out to her
                g = ease(kk(tt, GLASS, GLASS + 0.7)); x = lerp(1250, 1100, g); walk = tt * 9 if 0 < g < 1 else None
                arms, held = "point", "glass"
            C.append(("bondo2", x, y, s, look, arms, held, walk, 0, False, "flat"))
    elif set_ == "lobby":
        if LIN[0] <= tt < LIN[1] + 0.05:
            u = ease(kk(tt, LIN[0], LIN[1] - 0.3)); x, y, s = lp3((2060, 960, 1.85), LSTB, u)
            C.append(("bondo2", x, y, s, -1, "down", None, tt * 9 if u < 1 else None, 0, False, "flat"))
        else:
            u = ease(kk(tt, LOUT[0], LOUT[1])); x, y, s = lp3(LSTB, (2080, 960, 1.85), u)
            C.append(("bondo2", x, y, s, 1, "down", None, tt * 10 if u < 1 else None, 0, False, "flat"))
    elif set_ == "stairs":
        sh = shot_at(tt)
        if CLIMB[0] <= tt < CLIMB[1]:
            u = kk(tt, *CLIMB); C.append(("bondo2", 1150, lerp(1080, 420, u), lerp(1.95, 0.8, u), 0, "down", None, tt * 8, 0, True, "flat"))
            return C
        if DOWN[0] <= tt < DOWN[1] + 0.05:
            u = kk(tt, *DOWN); C.append(("bondo2", 1150, lerp(420, 1120, u), lerp(0.8, 2.0, u), 0, "down", None, tt * 9, 0, False, "flat"))
            return C
        for who, (x, y, s) in GROUPF.items():
            look = 1 if x < BMID[0] else -1
            arms = {"sawsan": "point", "tota": "scared", "shatta": "scared", "zalata": "hold"}[who]
            held = {"sawsan": "phone", "zalata": "notebook"}.get(who)
            e = {"sawsan": "happy", "tota": "scared", "shatta": "scared", "zalata": "shock"}[who]
            if tt >= STARE[0]: e = "shock" if who != "sawsan" else "smug"
            C.append((who, x, y, s, look, arms, held, None, 0, False, e))
        if ARRIVE[0] <= tt < LEAVE[0]:
            u = ease(kk(tt, *ARRIVE)); y = lerp(1300, BMID[1], u); s = lerp(2.15, BMID[2], u)
            back = tt < ARRIVE[1] + 0.1
            look = -1 if tt < T("L2_tota") + 0.3 or tt >= STARE[0] else -1
            C.append(("bondo2", BMID[0], y, s, look, "down", None, tt * 8 if u < 1 else None, 0, back, "sleepy"))
        elif LEAVE[0] <= tt < LEAVE[1]:
            u = ease(kk(tt, LEAVE[0] + 0.25, LEAVE[1])); y = lerp(BMID[1], 1360, u); s = lerp(BMID[2], 2.3, u)
            C.append(("bondo2", BMID[0], y, s, 0, "down", None, tt * 9 if 0 < u < 1 else None, 0, True, "flat"))
    return C

def person(lay, cam, who, x, y, s, tt, expr, look=0, arms="down", held=None, walk=None, sit=0, back=False, set_=""):
    k, lt = line_at(tt); talking = k is not None and WHO.get(k) == who
    if talking and not back: expr = expr_of(k, lt)
    mouth = float(ENV[k][min(int(lt * FPS) + 2, len(ENV[k]) - 1)]) if talking else 0.0
    blink = ((tt + len(who) * 0.37) % 3.6) < 0.11 and expr not in ("sleepy", "laugh", "shock", "shout", "gasp")
    if talking and arms == "down" and walk is None: arms = "talk"
    lean = 0.0 if talking else math.sin(tt * 1.7 + len(who)) * 0.04
    X, Y_ = W2S(cam, x, y); S = s * cam[2]
    h2 = "phone" if held == "phone" else (held if held in ("notebook",) else None)
    if back: draw_back(P(lay), who, X, Y_, S, tt, walk, arms, None)
    else: draw_char(P(lay), who, X, Y_, S, expr, mouth, look, blink, arms, tt, h2, lean, walk, sit=sit)
    if held == "glass" and not back:                               # a glass of water held out in the pointing hand
        sc = S * CH[who]["scale"]; gx = X + look * 84 * sc; gy = Y_ - 62 * sc - 72 * sc + 140 * sc - 140 * sc - 10 * sc
        p = P(lay); p.poly([(gx - 11 * sc, gy - 30 * sc), (gx + 11 * sc, gy - 30 * sc), (gx + 8 * sc, gy + 8 * sc), (gx - 8 * sc, gy + 8 * sc)], (200, 225, 255, 170), INK, 2 * sc)
        p.poly([(gx - 10 * sc, gy - 16 * sc), (gx + 10 * sc, gy - 16 * sc), (gx + 8 * sc, gy + 6 * sc), (gx - 8 * sc, gy + 6 * sc)], (120, 180, 240, 220), None)

SOF = (150, 62, 58, 255); SOF_D = (112, 42, 40, 255); SOF_L = (178, 84, 76, 255)
def sofa_back(p, cam):
    z = cam[2]; x0, x1, sy = SOFA
    a = W2S(cam, x0, sy - 230); b = W2S(cam, x1, sy + 6); p.rect(a[0], a[1], b[0], b[1], SOF_D, INK, 3 * z, 26 * z)
    for i in range(3):
        cx = x0 + 40 + i * (x1 - x0 - 80) / 3
        a = W2S(cam, cx + 6, sy - 205); b = W2S(cam, cx + (x1 - x0 - 80) / 3 - 6, sy - 10); p.rect(a[0], a[1], b[0], b[1], SOF, INK, 2.5 * z, 18 * z)
    a = W2S(cam, x0 - 10, sy); b = W2S(cam, x1 + 10, sy + 70); p.rect(a[0], a[1], b[0], b[1], SOF_L, INK, 3 * z, 12 * z)
    a = W2S(cam, x0 - 10, sy + 70); b = W2S(cam, x1 + 10, sy + 120); p.rect(a[0], a[1], b[0], b[1], SOF_D, INK, 3 * z, 6 * z)
def sofa_front(p, cam):
    z = cam[2]; x0, x1, sy = SOFA
    for xx in (x0 - 60, x1 - 10):
        a = W2S(cam, xx, sy - 120); b = W2S(cam, xx + 70, sy + 120); p.rect(a[0], a[1], b[0], b[1], SOF, INK, 3 * z, 22 * z)
    for xx in (x0 + 10, x1 - 30):
        a = W2S(cam, xx, sy + 120); b = W2S(cam, xx + 20, sy + 160); p.rect(a[0], a[1], b[0], b[1], (60, 36, 20, 255), INK, 2 * z, 3 * z)
def side_table(p, cam, tt):
    z = cam[2]; x, y = TABLE
    a = W2S(cam, x - 70, y - 190); b = W2S(cam, x + 70, y - 170); p.rect(a[0], a[1], b[0], b[1], (110, 70, 40, 255), INK, 2.5 * z, 4 * z)
    for xx in (x - 55, x + 45):
        a = W2S(cam, xx, y - 170); b = W2S(cam, xx + 10, y); p.rect(a[0], a[1], b[0], b[1], (90, 56, 32, 255), INK, 2 * z)
    j = W2S(cam, x - 25, y - 190); p.poly([(j[0] - 18 * z, j[1]), (j[0] + 18 * z, j[1]), (j[0] + 14 * z, j[1] - 60 * z), (j[0] - 14 * z, j[1] - 60 * z)], (200, 120, 70, 255), INK, 2 * z)
    if tt < GLASS + 0.35:
        g = W2S(cam, x + 30, y - 190); p.poly([(g[0] - 11 * z, g[1] - 34 * z), (g[0] + 11 * z, g[1] - 34 * z), (g[0] + 8 * z, g[1]), (g[0] - 8 * z, g[1])], (200, 225, 255, 170), INK, 2 * z)
def door_leaf(p, cam, tt):
    k = max(kk2(tt, *DOPEN) * (1 - kk2(tt, *DCLOSE)), kk2(tt, *ROPEN) * (1 - kk2(tt, *RCLOSE)))
    if k <= 0: return
    x0, y0, x1, y1 = DOOR; z = cam[2]
    a = W2S(cam, x0 + 18, y0 + 18); b = W2S(cam, x1 - 16, y1 - 2)
    p.rect(a[0], a[1], b[0], b[1], (60, 64, 90, int(255 * min(1, k * 1.4))), None, 0, 0)       # lobby light beyond
    w = (x1 - x0 - 34) * (1 - k * 0.82)
    L = W2S(cam, x0 + 18, y0 + 18); R = W2S(cam, x0 + 18 + w, y1 - 2)
    p.rect(L[0], L[1] - 6 * z * k, R[0], R[1] + 4 * z * k, (70, 44, 30, 255), INK, 2.5 * z, 2 * z)

def zzz(fr, cam, tt, wx, wy, until):
    if tt >= until: return
    z = cam[2]
    for i in range(3):
        u = ((tt * 0.5) + i / 3) % 1.0; a = int(255 * min(1, u * 4) * (1 - u))
        q = W2S(cam, wx + u * 30, wy - u * 90); lzt(fr, q[0], q[1], "z", int((24 + i * 8) * z * 0.6), (220, 230, 255), alpha=a)

def lzt(img, x, y, s, size, fill, outer=(45, 12, 8), alpha=255, rot=0, stroke=True):
    if size < 4: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = ImageFont.truetype(LZ, size)
    if stroke: d.text((x, y), s, font=f, fill=outer + (alpha,), stroke_width=max(3, size // 9), stroke_fill=outer + (alpha,), anchor="mm", direction="rtl", language="ar")
    d.text((x, y), s, font=f, fill=fill + (alpha,), anchor="mm", direction="rtl", language="ar")
    if rot: lay = lay.rotate(rot, center=(x, y), resample=Image.BICUBIC)
    img.paste(lay, (0, 0), lay)

def sub_chunk(img, tt, cx, cy, size, maxw=None):
    k, lt = line_at(tt)
    if not k or k not in CHUNKS: return
    cur = None
    for off, txt, key in CHUNKS[k]:
        if lt >= off: cur = (off, txt, key)
    if cur is None: return
    off, txt, key = cur; sc = popk(lt, off, 0.15) if lt - off < 0.15 else 1
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    sz = size
    if maxw:
        while sz > 30 and d.textlength(txt, font=ImageFont.truetype(LZ, sz), direction="rtl", language="ar") > maxw: sz -= 4
    f = ImageFont.truetype(LZ, max(6, int(sz * sc)))
    kw = dict(font=f, direction="rtl", language="ar", stroke_width=max(4, sz // 10), stroke_fill=(10, 10, 10, 255))
    if key and key in txt:
        a, b = txt.split(key, 1); parts = [(a, (255, 255, 255)), (key, (255, 214, 60)), (b, (255, 255, 255))]
    else: parts = [(txt, (255, 255, 255))]
    widths = [d.textlength(s, font=f, direction="rtl", language="ar") if s else 0 for s, _ in parts]
    tot = sum(widths); x = cx + tot / 2
    for (s, col), w in zip(parts, widths):
        if s: d.text((x - w, cy), s, fill=col + (255,), anchor="lm", **kw)
        x -= w
    nm, ncol = NAME[WHO[k]]; fn = ImageFont.truetype(LZ, int(size * 0.62))
    nw = d.textlength(nm, font=fn, direction="rtl", language="ar"); nx = cx + tot / 2 - nw / 2 - 10; ny = cy - size * 0.95
    d.rounded_rectangle([nx - nw / 2 - 18, ny - size * 0.38, nx + nw / 2 + 18, ny + size * 0.38], int(size * 0.3), fill=ncol + (235,))
    d.text((nx, ny), nm, font=fn, fill=(20, 12, 8, 255), anchor="mm", direction="rtl", language="ar")
    img.paste(lay, (0, 0), lay)

def live_badge(fr, cam, tt):
    x, y, s = GROUPF["sawsan"]; q = W2S(cam, x + 70, y - 330 * s); z = cam[2]
    d = ImageDraw.Draw(fr, "RGBA"); w = 70 * z / 2; h = 26 * z / 2
    if int(tt * 2) % 2 == 0: d.ellipse([q[0] - w - 22 * z / 2, q[1] - 8 * z / 2, q[0] - w - 6 * z / 2, q[1] + 8 * z / 2], fill=(255, 40, 40, 255))
    d.rounded_rectangle([q[0] - w, q[1] - h, q[0] + w, q[1] + h], int(8 * z / 2), fill=(220, 30, 40, 235))
    lzt(fr, q[0], q[1], "لايف", int(34 * z / 2), (255, 255, 255), stroke=False)

def scene(tt, cam, size, set_):
    Wd, Hd = size; x0, y0, z = cam
    box = (x0, y0, x0 + Wd / z, y0 + Hd / z)
    img = BG[set_].resize((int(Wd * SS), int(Hd * SS)), Image.BICUBIC, box=box)
    if z > 2.2: img = img.filter(ImageFilter.GaussianBlur(min(2.5, (z - 2.1) * 1.4)))
    pl = Image.new("RGBA", img.size, (0, 0, 0, 0)); p = P(pl)
    C = cast(set_, tt)
    if set_ == "room":
        door_leaf(p, cam, tt); sofa_back(p, cam)
        for who, x, y, s, look, arms, held, walk, sit, back, e in C:
            if sit: person(pl, cam, who, x, y, s, tt, e, look, arms, held, walk, sit, back)
        sofa_front(p, cam); side_table(p, cam, tt)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    for who, x, y, s, look, arms, held, walk, sit, back, e in sorted(C, key=lambda c: c[2]):
        if set_ == "room" and sit: continue
        person(lay, cam, who, x, y, s, tt, e, look, arms, held, walk, sit, back)
    pl = tint_layer(pl, CTINT[set_], 0.85); lay = tint_layer(lay, CTINT[set_], 0.85)
    img.paste(pl, (0, 0), pl); img.paste(lay, (0, 0), lay)
    fr = img.resize((Wd, Hd), Image.LANCZOS)
    if set_ == "room":
        zzz(fr, cam, tt, AZS[0] + 20, AZS[1] - 330, WAKE2); zzz(fr, cam, tt, BDS[0] - 20, BDS[1] - 330, WAKE)
        if WAKE <= tt < WAKE + 0.8:
            c = W2S(cam, BDS[0], BDS[1] - 420); lzt(fr, c[0], c[1], "؟!", int(60 * z * popk(tt, WAKE, 0.2)) or 1, (255, 214, 60))
        if LOOK <= tt < LAUGH + 0.4:
            c = W2S(cam, AZS[0] + 10, AZS[1] - 420); lzt(fr, c[0], c[1], "…", int(70 * z * popk(tt, LOOK + 0.3, 0.2)) or 1, (255, 214, 60))
    if set_ == "stairs" and not (CLIMB[0] <= tt < CLIMB[1] or DOWN[0] <= tt < DOWN[1]): live_badge(fr, cam, tt)
    return fr

def endcard(fr, tt, sh, Wd, Hd):
    k = kk(tt, sh["start"], sh["start"] + 0.4)
    fr = ImageEnhance.Brightness(fr).enhance(1 - 0.55 * k).filter(ImageFilter.GaussianBlur(6 * k))
    sc = popk(tt, sh["start"] + 0.1, 0.3); vert = Hd > Wd
    if sc > 0: lzt(fr, Wd / 2, Hd * (0.36 if vert else 0.33), "تابع بندق وعزيزة…", int((118 if vert else 116) * sc), (255, 214, 90))
    if tt >= sh["start"] + 0.5:
        logo(fr, Wd / 2, Hd * (0.56 if vert else 0.64), 130); text(fr, Wd / 2, Hd * (0.56 if vert else 0.64) + 140, "@shattawzalata", 52, (255, 214, 90))
    return fr

_src = open(ROOT + "/brand/pro.py", encoding="utf-8").read()
exec(_src[_src.index("CHILI = "):_src.index("def radial")])
os.chdir(ROOT + "/daily/22")

def subtitle(img, tt): sub_chunk(img, tt, W / 2, H - 85, 64)
HOOK = "دوشة نص الليل!"
_FREEZE = {}
def frame(tt):
    sh = shot_at(tt)
    if sh["set"] == "end":
        if "h" not in _FREEZE: _FREEZE["h"] = scene(sh["start"] - 0.05, cam_at(shots[-2], sh["start"] - 0.05), (W, H), shots[-2]["set"])
        return finish(endcard(_FREEZE["h"].copy(), tt, sh, W, H), tt)
    fr = scene(tt, cam_at(sh, tt), (W, H), sh["set"])
    if tt < 3.0:
        a_ = int(255 * min(1, (3.0 - tt) / 0.3)); d = ImageDraw.Draw(fr, "RGBA")
        d.rounded_rectangle([W / 2 - 400, 40, W / 2 + 400, 150], 30, fill=(20, 12, 8, int(a_ * 0.8)))
        lzt(fr, W / 2, 95, HOOK, int(76 * popk(tt, 0.0, 0.25)) or 76, (255, 214, 90), alpha=a_)
    return finish(fr, tt)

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
VIGV = VIG.resize((1080, 1920))
def vertical(_base, tt):
    sh = shot_at(tt)
    if sh["set"] == "end":
        if "v" not in _FREEZE: _FREEZE["v"] = scene(sh["start"] - 0.05, vcam(shots[-2], sh["start"] - 0.05), (1080, 1920), shots[-2]["set"])
        return endcard(_FREEZE["v"].copy(), tt, sh, 1080, 1920)
    fr = scene(tt, vcam(sh, tt), (1080, 1920), sh["set"])
    fr = ImageChops.multiply(fr, VIGV)
    if tt < 3.0:
        a_ = int(255 * min(1, (3.0 - tt) / 0.3)); d = ImageDraw.Draw(fr, "RGBA")
        d.rounded_rectangle([140, 240, 940, 440], 40, fill=(20, 12, 8, int(a_ * 0.75)))
        lzt(fr, 540, 340, HOOK, int(100 * popk(tt, 0.0, 0.25)) or 100, (255, 214, 90), alpha=a_)
    sub_chunk(fr, tt, 530, 600, 76, maxw=940)
    return fr

def tone(f, dur, amp, decay=3.0):
    d_ = np.arange(int(SR * dur)) / SR; return (np.sin(2 * np.pi * f * d_) * np.exp(-d_ * decay) * amp).astype(np.float32)
def build_audio(path="mix.wav"):
    n = int(TOTAL * SR) + SR * 2; buf = np.zeros(n, dtype=np.float32); r = np.random.default_rng(22)
    mix_into(buf, lowpass(r.normal(0, 1, n).astype(np.float32), 300) * 0.012, 0, 1.0)
    crowd = SFXF["crowd"].copy()
    # muffled in the room (0 → door), loud in the lobby/stairs, muffled again back in the room
    def seg(a, b, g, lp=None):
        x = crowd[int(a * SR):int(b * SR)].copy()
        if lp: x = lowpass(x, lp)
        k = min(len(x), int(SR * 0.3)); x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k); mix_into(buf, x * g, a, 1.0)
    seg(0.0, DOPEN[0], 0.35, 700); seg(DOPEN[0], LIN[0], 0.55, 1500); seg(LIN[0], CLIMB[1], 0.7); seg(CLIMB[1], T("L1_bawwab"), 0.8)
    seg(STARE[0], DOWN[1], 0.45); seg(DOWN[1], RIN[0] + 1.6, 0.35, 1500)
    for t0 in [STAND + 0.2 + i * 0.42 for i in range(7)] + [LIN[0] + i * 0.4 for i in range(7)] + [LOUT[0] + i * 0.38 for i in range(6)] + [RIN[0] + 0.4 + i * 0.42 for i in range(5)]:
        mix_into(buf, lowpass(r.normal(0, 1, int(SR * 0.05)).astype(np.float32), 900) * np.exp(-np.arange(int(SR * 0.05)) / SR * 70) * 0.22, t0, 1.0)
    for t0 in [CLIMB[0] + i * 0.3 for i in range(6)] + [DOWN[0] + i * 0.28 for i in range(6)]:
        mix_into(buf, lowpass(r.normal(0, 1, int(SR * 0.06)).astype(np.float32), 600) * np.exp(-np.arange(int(SR * 0.06)) / SR * 50) * 0.3, t0, 1.0)
    d_ = np.arange(int(SR * 0.7)) / SR
    creak = (np.sin(2 * np.pi * (180 + 260 * d_ + 40 * np.sin(d_ * 37)) * d_) * 0.09 * np.minimum(1, (0.7 - d_) * 6)).astype(np.float32)
    for t0 in (DOPEN[0], ROPEN[0]): mix_into(buf, creak, t0, 1.0)
    for t0 in (DCLOSE[1] - 0.05, RCLOSE[1] - 0.05): mix_into(buf, tone(90, 0.3, 0.25, 9), t0, 1.0)
    mix_into(buf, SFXF["gasp"] * 0.5, WAKE, 1.0)
    for t0 in (LIN[0], CLIMB[0], ARRIVE[0], LEAVE[0], DOWN[0], LOUT[0], RIN[0], LOOK): mix_into(buf, SFXF["whoosh"] * 0.25, t0 - 0.1, 1.0)
    mix_into(buf, tone(330, 0.5, 0.12, 4) + tone(311, 0.5, 0.1, 4), LOOK + 0.1, 1.0)
    for k_, f in enumerate((784, 988, 1175, 1568)): mix_into(buf, tone(f, 0.4, 0.14, 6), TOTAL - 2.5 + k_ * 0.09, 1.0)
    rms = lambda x: float(np.sqrt(np.mean(x ** 2))) + 1e-9; ref = []
    for st, k in lines:
        if k == "GROUP": continue
        v = AUD[k] / max(1e-6, np.percentile(np.abs(AUD[k]), 99.5)) * 0.8
        ref.append(rms(v)); mix_into(buf, v, st, 1.0)
    g = AUD["GROUP"][:int(SR * LU)].copy(); g[-int(SR * 0.4):] *= np.linspace(1, 0, int(SR * 0.4))
    mix_into(buf, g / rms(g) * float(np.mean(ref)) * 1.2, LAUGH, 1.0)
    write_wav(buf[:int(TOTAL * SR)], path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    if sys.argv[1:2] == ["stills"]: render(None, None, [float(v) for v in sys.argv[2:]])
    elif sys.argv[1:2] == ["times"]:
        for s_ in shots: print(s_["set"], round(s_["start"], 2), round(s_["end"], 2), s_.get("tin", ""))
        for st, k in lines: print(k, round(st, 2))
    elif sys.argv[1:2] == ["part"]:
        i, n = int(sys.argv[2]), int(sys.argv[3]); a = round(TOTAL * i / n * FPS) / FPS; b = round(TOTAL * (i + 1) / n * FPS) / FPS
        render(f"h_{i}.mp4", f"v_{i}.mp4", None, a, b)
    elif sys.argv[1:2] == ["audio"]: build_audio()
