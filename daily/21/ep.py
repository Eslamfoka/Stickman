# «يوميات بندق وعزيزة» — «الكلب» (daily/21, 29/11) — the owner's pick (folk joke «الأسد», our own staging).
# Canonical «الشارع قدام العمارة» at night (s2/bg/street_car.png; camera never frames the parked car on the right).
# They walk home from the market (motion + sound on frame 1). A street dog sleeping by the door wakes and barks.
# Aziza throws her slipper — BONK — and runs for the door: «اجري يا راجل!». Bandaq stays put with the shopping:
# «وأنا أجري ليه؟ هو أنا اللي ضربته؟» → astonished CU on the dog, then on Aziza → audience laugh (sound only) → end card.
import sys; sys.path.insert(0, next(str(p / "s1e1") for p in __import__("pathlib").Path(__file__).resolve().parents if (p / "s1e1" / "paths.py").is_file())); from paths import ROOT, DELIVERY
exec(open(ROOT + "/trend/01/kit.py", encoding="utf-8").read())
from PIL import ImageFont
os.chdir(ROOT + "/daily/21")
SERIES = "يوميات شطة وزلطة"; EPT = "الكلب"
LZ = ROOT + "/brand/fonts/Lalezar-Regular.ttf"
SFXF = {n: load_audio(f"sfx/{n}.mp3") for n in ("whoosh", "gasp", "bark", "bonk")}
KEYS = ["L1_bawwab", "L2_aziza", "L3_aziza", "L4_aziza", "L5_aziza", "L6_bawwab", "GROUP"]
SUB = {"L1_bawwab": "الجرجير غلي يا عزيزة.", "L2_aziza": "كل حاجة غليت… إلا انت.", "L3_aziza": "يا ساتر! كلب!",
       "L4_aziza": "امشي! امشي!", "L5_aziza": "اجري يا راجل!", "L6_bawwab": "وأنا أجري ليه؟ هو أنا اللي ضربته؟", "GROUP": ""}
CHUNKS = {"L1_bawwab": [(0.0, "الجرجير غلي يا عزيزة.", "غلي")],
          "L2_aziza": [(0.0, "كل حاجة غليت…", "غليت"), (2.4, "إلا انت.", "إلا انت")],
          "L3_aziza": [(0.0, "يا ساتر! كلب!", "كلب")],
          "L4_aziza": [(0.0, "امشي! امشي!", "امشي")],
          "L5_aziza": [(0.0, "اجري يا راجل!", "اجري")],
          "L6_bawwab": [(0.0, "وأنا أجري ليه؟", "ليه"), (1.75, "هو أنا اللي ضربته؟", "ضربته")]}
WHO = {k: ("aziza" if "aziza" in k else "bondo2") for k in SUB}; WHO["GROUP"] = "-"
NAME = {"bondo2": ("بندق", (230, 170, 110)), "aziza": ("عزيزة", (255, 110, 170))}
EXPR = {"L1_bawwab": "sad", "L2_aziza": "smug", "L3_aziza": "gasp", "L4_aziza": "shout", "L5_aziza": "scared",
        "L6_bawwab": "flat", "GROUP": "laugh"}
load_lines(KEYS)
STREET = _ld(ROOT + "/s2/bg/street_car.png")
def W2S(cam, x, y): x0, y0, z = cam; return (x - x0) * z, (y - y0) * z

FEET = 806                       # sidewalk line
DOORX, STEPY = 768, 742          # building door centre / top step
DOG = (905, 808)                 # where the dog sleeps (right of the door; the parked car stays out of frame)

# ---------------- timeline ----------------
lines.clear(); shots.clear(); sfx.clear(); shakes.clear()
CAM = lambda cx, cy, z: (cx, cy, z)
WALK = (0.0, 6.6)                                   # they walk in from the left while talking
t = say(0.45, "L1_bawwab") + 0.25
shot("st", 0.0, t, CAM(300, 660, 2.05), CAM(400, 665, 2.15), v=(CAM(170, 690, 2.6), CAM(420, 690, 2.65)))
s = t; t = say(t, "L2_aziza") + 0.15
shot("st", s, t, CAM(520, 650, 2.3), CAM(540, 655, 2.45), tin="whip", v=(CAM(535, 690, 2.7), CAM(540, 690, 2.8)))
WAKE = t; GROWL = WAKE + 0.15; BARK = WAKE + 1.05             # the dog lifts its head, growls, then BARK BARK
shot("st", WAKE, BARK + 0.5, CAM(880, 740, 3.0), CAM(900, 748, 3.35), tin="zoom", v=(CAM(905, 740, 3.2), CAM(905, 745, 3.4)))
shakes.append((BARK, 10)); shakes.append((BARK + 0.32, 8))
s = BARK + 0.5; t = say(s + 0.05, "L3_aziza") + 0.05
shot("st", s, t, CAM(640, 600, 3.0), CAM(650, 610, 3.2), ease="crash", tin="whipl", v=(CAM(610, 650, 3.4), CAM(612, 655, 3.6)))
THROW = t + 0.05                                    # «امشي!» — slipper off, wind-up, throw
s = t; t = say(THROW, "L4_aziza")
FLY = (t - 0.35, t + 0.25); HIT = FLY[1]
shot("st", s, HIT + 0.55, CAM(760, 650, 1.95), CAM(780, 655, 2.0), v=(CAM(740, 700, 2.3), CAM(760, 700, 2.35)))
shakes.append((HIT, 16))
RUN = HIT + 0.45; s = HIT + 0.55; t = say(RUN + 0.05, "L5_aziza")
DOORIN = (RUN, t + 0.55)                            # she runs to the door, back to camera, up the step
shot("st", s, t + 0.35, CAM(640, 640, 1.9), CAM(700, 630, 1.95), tin="whip", v=(CAM(650, 690, 2.5), CAM(740, 670, 2.6)))
PUNCH = t + 0.45; s = t + 0.35; t = say(PUNCH, "L6_bawwab") + 0.2
shot("st", s, t, CAM(520, 610, 2.7), CAM(520, 615, 2.95), tin="zoom", v=(CAM(480, 650, 3.2), CAM(480, 655, 3.4)))
DOGCU = t; shot("st", t, t + 0.95, CAM(880, 740, 3.5), CAM(880, 740, 3.7), ease="crash", tin="whip", v=(CAM(900, 745, 3.4), CAM(900, 745, 3.6)))
t += 0.95; AZCU = t
shot("st", t, t + 0.95, CAM(DOORX, 590, 3.3), CAM(DOORX, 590, 3.5), ease="crash", tin="whipl", v=(CAM(DOORX, 600, 3.4), CAM(DOORX, 600, 3.6)))
t += 0.95; LAUGH = t - 0.15; say(LAUGH, "GROUP"); LU = min(2.8, DUR["GROUP"])
shot("st", t, LAUGH + LU, CAM(680, 640, 1.95), CAM(680, 640, 1.85), tin="zoom", v=(CAM(680, 690, 2.4), CAM(680, 690, 2.3)))
t = LAUGH + LU
shot("end", t, t + 2.6, None, v=None); t += 2.6
TOTAL = t

# ---------------- who is where ----------------
AZ0, AZ1 = (230, FEET, 1.05), (600, FEET, 1.05)
BD0, BD1 = (70, FEET, 1.08), (470, FEET, 1.08)
def walker(p0, p1, win, tt, rate=8):
    u = ease(kk(tt, *win)); moving = 0 < kk(tt, *win) < 1
    return lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u), lerp(p0[2], p1[2], u), (tt * rate if moving else None)

def arms_at(sched, tt, d=0.2):
    prev = sched[0][1]
    for i, (t0, pose) in enumerate(sched):
        if tt < t0: break
        prev = pose
    return prev

def aziza_state(tt):
    """x, y, s, look, arms, held, walk, back, expr, hop"""
    x, y, s, w = walker(AZ0, AZ1, (0.0, 5.4), tt, 9)
    look, back, hop = 1, False, 0.0
    arms = "down" if w is not None else "hips"; held = None
    e = "neutral"
    if T("L2_aziza") - 0.1 <= tt < WAKE: look = -1; e = "smug"; arms = "hips"; held = None
    if tt >= WAKE: held = None; arms = "scared" if tt >= BARK else "hips"; e = "shock" if tt >= GROWL + 0.3 else "neutral"
    if BARK <= tt < BARK + 0.35: hop = math.sin((tt - BARK) / 0.35 * math.pi) * 40
    if tt >= THROW - 0.2: arms, held, e = "raise", "slipper", "shout"
    if tt >= FLY[0]: arms, held = "point", None
    if tt >= RUN:                                    # runs to the door, back to camera
        u = ease(kk(tt, *DOORIN)); x = lerp(600, DOORX, u); y = lerp(FEET, STEPY, u); s = lerp(1.05, 0.98, u)
        back = u < 1; w = tt * 14 if u < 1 else None; arms = "up" if u < 1 else "scared"; look = -1; e = "scared"
    if tt >= AZCU - 0.05: e = "gasp"; arms = "scared"; look = -1
    if tt >= LAUGH + 0.2: e = "gasp"
    return x, y, s, look, arms, held, w, back, e, hop

def bandaq_state(tt):
    x, y, s, w = walker(BD0, BD1, (0.0, 5.8), tt, 8)
    look = 1; e = "sad" if tt < T("L2_aziza") + 2.4 else "flat"
    arms = "hold"; held = "basket"
    if WAKE <= tt < PUNCH: e = "sleepy" if (tt * 0.8) % 2 < 1.3 else "flat"
    if tt >= PUNCH: e = "flat"; look = 1
    if tt >= AZCU: e = "flat"
    return x, y, s, look, arms, held, w, e

# ---------------- the dog (new recurring street-dog prop, drawn in code) ----------------
DOGC = (196, 150, 96, 255); DOGD = (150, 108, 64, 255); DOGL = (236, 214, 178, 255)
def dog_state(tt):
    """mode, head-lift 0..1, mouth 0..1, look (+1 right / -1 left), ears 0 floppy .. 1 straight up, stars"""
    if tt < WAKE: return "sleep", 0.0, 0.0, -1, 0.0, False
    lift = ease(kk(tt, WAKE, WAKE + 0.5))
    mouth = 0.0
    for b in (BARK, BARK + 0.32):
        if 0 <= tt - b < 0.22: mouth = 1.0 - (tt - b) / 0.22 * 0.4
    if GROWL <= tt < BARK: mouth = 0.18 + 0.05 * math.sin(tt * 40)
    mode = "stand" if tt >= BARK - 0.15 else "sit"
    stars = HIT <= tt < PUNCH + 0.6
    ears = 0.55 if tt < HIT else 0.3
    if tt >= PUNCH + 1.6 or tt >= DOGCU: ears, mouth = 1.0, 0.25
    look = -1
    return mode, lift, mouth, look, ears, stars

def draw_dog(p, cam, tt, x, y, s):
    mode, lift, mouth, look, ears, stars = dog_state(tt); z = cam[2]; S = s * z
    X, Y = W2S(cam, x, y); f = look            # f = -1 faces left (toward the people)
    wag = math.sin(tt * (14 if mode != "sleep" else 2)) * (0.5 if mode != "sleep" else 0.15)
    if mode == "sleep":
        br = math.sin(tt * 2.4) * 2 * S
        p.ell(X, Y - 22 * S - br, 58 * S, 24 * S + br, DOGC, INK, 3 * S)                          # curled body
        tx = X - f * 56 * S; p.line([(tx, Y - 26 * S), (tx - f * 26 * S, Y - 40 * S + wag * 10 * S)], INK, 7 * S)
        p.line([(tx, Y - 26 * S), (tx - f * 26 * S, Y - 40 * S + wag * 10 * S)], DOGD, 4 * S)
        hx, hy = X + f * 52 * S, Y - 26 * S - lift * 40 * S
    else:
        body_y = Y - (52 if mode == "stand" else 40) * S
        legs = [(-34, 0), (-20, 0), (22, 0), (36, 0)]
        for i, (lx, _) in enumerate(legs):
            k = (abs(math.sin(tt * 30)) * 4 * S) if mode == "stand" and 0 <= tt - BARK < 0.6 else 0
            p.line([(X + lx * S, body_y + 8 * S), (X + lx * S, Y - k)], INK, 7 * S); p.line([(X + lx * S, body_y + 8 * S), (X + lx * S, Y - k)], DOGC, 4 * S)
        p.ell(X, body_y, 52 * S, 24 * S, DOGC, INK, 3 * S)
        p.ell(X + f * 8 * S, body_y + 6 * S, 30 * S, 12 * S, DOGL, None)                         # light belly
        tx = X - f * 48 * S; tail_up = 34 * S
        p.line([(tx, body_y - 6 * S), (tx - f * 20 * S, body_y - tail_up + wag * 14 * S)], INK, 7 * S)
        p.line([(tx, body_y - 6 * S), (tx - f * 20 * S, body_y - tail_up + wag * 14 * S)], DOGD, 4 * S)
        hx, hy = X + f * 50 * S, body_y - 30 * S - lift * 6 * S
    hr = 30 * S
    # ears (behind the head): floppy → straight up when astonished
    for side in (-1, 1):
        ex = hx + side * 18 * S
        tipx = ex + side * (16 - 12 * ears) * S; tipy = hy - hr * 0.5 - (6 + 34 * ears) * S + (1 - ears) * 30 * S
        p.poly([(ex - 9 * S, hy - hr * 0.55), (ex + 9 * S, hy - hr * 0.55), (tipx, tipy)], DOGD, INK, 2.5 * S)
    p.ell(hx, hy, hr, hr * 0.9, DOGC, INK, 3 * S)                                                 # head
    sx, sy = hx + f * 22 * S, hy + 8 * S                                                          # snout
    p.ell(sx, sy, 17 * S, 12 * S, DOGL, INK, 2.5 * S); p.ell(sx + f * 12 * S, sy - 5 * S, 5 * S, 4 * S, INK, None)
    if mouth > 0.05:
        p.ell(sx + f * 2 * S, sy + 10 * S, 10 * S, 3 * S + 11 * S * mouth, (120, 30, 40, 255), INK, 2 * S)
        if mouth > 0.5: p.ell(sx + f * 2 * S, sy + 13 * S + 6 * S * mouth, 6 * S, 4 * S, (230, 90, 110, 255), None)
    # eyes
    shocked = ears >= 0.95
    if mode == "sleep" and lift < 0.3:
        for ox in (-8, 10): p.arc(hx + f * ox * S, hy - 6 * S, 5 * S, 3 * S, 0, 180, INK, 2.5 * S)
    else:
        er = (11 if shocked else 6) * S
        for ox in (-8, 12):
            ex_, ey_ = hx + f * ox * S, hy - 8 * S
            p.ell(ex_, ey_, er, er, (255, 255, 255, 255), INK, 2 * S); p.ell(ex_ + f * 2 * S, ey_, er * 0.45, er * 0.45, INK, None)
        if not shocked and HIT <= tt < DOGCU:          # dizzy brows after the bonk
            p.line([(hx - 16 * S, hy - 20 * S), (hx + 2 * S, hy - 16 * S)], INK, 2.5 * S)
    p.ell(hx - f * 12 * S, hy + 4 * S, 6 * S, 4 * S, (235, 140, 130, 120), None)                   # cheek
    return hx, hy, hr, stars

def zzz(fr, cam, tt, hx, hy):
    if tt >= WAKE: return
    d = ImageDraw.Draw(fr, "RGBA"); z = cam[2]
    for i in range(3):
        u = ((tt * 0.5) + i / 3) % 1.0; a = int(255 * min(1, u * 4) * (1 - u))
        lzt(fr, hx - 20 * z + u * 30 * z, hy - 40 * z - u * 90 * z, "z", int((26 + i * 8) * z * 0.9), (220, 230, 255), alpha=a)

def star_ring(fr, cam, tt, hx, hy, hr):
    d = ImageDraw.Draw(fr, "RGBA"); z = cam[2]; k = popk(tt, HIT, 0.2)
    for i in range(5):
        a_ = tt * 5 + i / 5 * 2 * math.pi; cx = hx + math.cos(a_) * hr * 1.4; cy = hy - hr * 1.05 + math.sin(a_) * hr * 0.35
        r = 9 * z * k; pts = []
        for j in range(10):
            rr = r if j % 2 == 0 else r * 0.45; aa = j / 10 * 2 * math.pi - math.pi / 2
            pts.append((cx + math.cos(aa) * rr, cy + math.sin(aa) * rr))
        d.polygon(pts, fill=(255, 220, 60, 255), outline=(60, 40, 0, 255))

def slipper_fly(p, cam, tt, ax, ay, dx, dy):
    if not (FLY[0] <= tt < HIT + 0.45): return
    z = cam[2]
    if tt < HIT:
        u = kk(tt, *FLY); x = lerp(ax, dx, u); y = lerp(ay, dy, u) - math.sin(u * math.pi) * 120
        rot = u * 720
    else:                                     # bounces off the head and drops
        u = kk(tt, HIT, HIT + 0.45); x = dx + 60 * u; y = dy - math.sin(u * math.pi) * 70 + u * 80; rot = 720 + u * 360
    X, Y = W2S(cam, x, y); r = math.radians(rot); S = 1.7 * z
    pts = [(X + math.cos(r) * px - math.sin(r) * py, Y + math.sin(r) * px + math.cos(r) * py) for px, py in ((-10 * S, -20 * S), (10 * S, -20 * S), (10 * S, 20 * S), (-10 * S, 20 * S))]
    p.poly(pts, (60, 140, 200, 255), INK, 2 * S)
    if tt < HIT:                              # speed lines
        for k in range(3):
            q = W2S(cam, x - 40 - k * 22, y + (k - 1) * 10); p.line([(q[0], q[1]), (q[0] - 30 * z, q[1])], (255, 255, 255, 180), 2 * z)

def bonk_burst(fr, cam, tt, hx, hy):
    if not (HIT <= tt < HIT + 0.35): return
    d = ImageDraw.Draw(fr, "RGBA"); z = cam[2]; u = kk(tt, HIT, HIT + 0.35)
    for i in range(10):
        a_ = i / 10 * 2 * math.pi; r0, r1 = 20 * z, (30 + 70 * u) * z
        d.line([(hx + math.cos(a_) * r0, hy - 30 * z + math.sin(a_) * r0), (hx + math.cos(a_) * r1, hy - 30 * z + math.sin(a_) * r1)], fill=(255, 240, 160, int(255 * (1 - u))), width=max(2, int(4 * z)))
    lzt(fr, hx + 40 * z, hy - 90 * z, "طاخ!", int(70 * z / 2 * popk(tt, HIT, 0.15)) or 1, (255, 214, 60))

def kk2(tt, a, b): return max(0.0, min(1.0, (tt - a) / max(1e-6, b - a)))
def popk(tt, t0, d=0.22):
    u = kk(tt, t0, t0 + d); return 0 if u <= 0 else (1 + 0.25 * math.sin(u * math.pi)) if u < 1 else 1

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

def person(lay, cam, who, x, y, s, tt, expr, look=0, arms="down", lean=0.0, held=None, walk=None, back=False, hop=0.0):
    k, lt = line_at(tt); talking = k is not None and WHO.get(k) == who
    if talking and not back: expr = expr_of(k, lt)
    mouth = float(ENV[k][min(int(lt * FPS) + 2, len(ENV[k]) - 1)]) if talking else 0.0
    blink = ((tt + len(who) * 0.37) % 3.6) < 0.11 and expr not in ("sleepy", "laugh", "shock", "angry", "shout", "gasp")
    if talking and arms == "down" and walk is None: arms = "talk"
    if not talking: lean += math.sin(tt * 1.7 + len(who)) * 0.04
    X, Y_ = W2S(cam, x, y - hop); S = s * cam[2]
    if back: draw_back(P(lay), who, X, Y_, S, tt, walk, arms, held)
    else: draw_char(P(lay), who, X, Y_, S, expr, mouth, look, blink, arms, tt, held, lean, walk)

def scene(tt, cam, size):
    Wd, Hd = size; x0, y0, z = cam
    box = (x0, y0, x0 + Wd / z, y0 + Hd / z)
    img = STREET.resize((int(Wd * SS), int(Hd * SS)), Image.BICUBIC, box=box)
    if z > 2.2: img = img.filter(ImageFilter.GaussianBlur(min(2.5, (z - 2.1) * 1.4)))
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); p = P(lay)
    hx, hy, hr, stars = draw_dog(p, cam, tt, *DOG, 1.0)
    ax, ay, as_, alook, aarms, aheld, aw, aback, ae, ahop = aziza_state(tt)
    bx, by, bs, blook, barms, bheld, bw, be = bandaq_state(tt)
    order = [("bondo2", by), ("aziza", ay)]
    for who, _ in sorted(order, key=lambda o: o[1]):
        if who == "aziza": person(lay, cam, "aziza", ax, ay, as_, tt, ae, alook, aarms, 0.25 if THROW <= tt < HIT else 0.0, aheld, aw, aback, ahop)
        else: person(lay, cam, "bondo2", bx, by, bs, tt, be, blook, barms, 0.0, bheld, bw)
    hand = (ax + 45 * as_, ay - 175 * as_)
    slipper_fly(p, cam, tt, hand[0], hand[1], DOG[0] + 50, DOG[1] - 70)
    lay = tint_layer(lay, (200, 210, 245), 0.9)                       # cool street-lamp night on the cast
    img = ImageEnhance.Brightness(img).enhance(1.05)
    img.paste(lay, (0, 0), lay)
    fr = img.resize((Wd, Hd), Image.LANCZOS)
    HX, HY, HR = hx, hy, hr
    zzz(fr, cam, tt, HX, HY)
    if stars and tt < DOGCU: star_ring(fr, cam, tt, HX, HY, HR)
    bonk_burst(fr, cam, tt, HX, HY)
    if BARK <= tt < BARK + 0.6:                                         # «هَوْ! هَوْ!»
        for i, b in enumerate((BARK, BARK + 0.32)):
            if b <= tt < b + 0.3: lzt(fr, HX - 110 * z / 2.6 - i * 30 * z / 2.6, HY - 80 * z / 2.6 - i * 40 * z / 2.6, "هَوْ!", int(64 * z / 2.6 * popk(tt, b, 0.12)) or 1, (255, 255, 255), rot=8 - 16 * i)
    if tt >= DOGCU and tt < AZCU:                                       # «?!» over the astonished dog
        lzt(fr, HX + 6, HY - HR * 2.2, "؟!", int(80 * popk(tt, DOGCU + 0.1, 0.18)) or 1, (255, 214, 60))
    if tt >= AZCU and tt < LAUGH + 0.3:
        c = W2S(cam, ax, ay - 250 * as_); lzt(fr, c[0], c[1] - 20, "!!", int(70 * popk(tt, AZCU + 0.1, 0.18)) or 1, (255, 214, 60))
    return fr

def endcard(fr, tt, sh, Wd, Hd):
    """growth rule 30: ONE ask only"""
    k = kk(tt, sh["start"], sh["start"] + 0.4)
    fr = ImageEnhance.Brightness(fr).enhance(1 - 0.55 * k).filter(ImageFilter.GaussianBlur(6 * k))
    sc = popk(tt, sh["start"] + 0.1, 0.3); vert = Hd > Wd
    if sc > 0: lzt(fr, Wd / 2, Hd * (0.36 if vert else 0.33), "تابع بندق وعزيزة…", int((118 if vert else 116) * sc), (255, 214, 90))
    if tt >= sh["start"] + 0.5:
        logo(fr, Wd / 2, Hd * (0.56 if vert else 0.64), 130); text(fr, Wd / 2, Hd * (0.56 if vert else 0.64) + 140, "@shattawzalata", 52, (255, 214, 90))
    return fr

_src = open(ROOT + "/brand/pro.py", encoding="utf-8").read()
exec(_src[_src.index("CHILI = "):_src.index("def radial")])
os.chdir(ROOT + "/daily/21")

def subtitle(img, tt): sub_chunk(img, tt, W / 2, H - 85, 64)

HOOK = "مين اللي ضرب الكلب؟!"
_FREEZE = {}
def frame(tt):
    sh = shot_at(tt)
    if sh["set"] == "end":
        if "h" not in _FREEZE: _FREEZE["h"] = scene(sh["start"] - 0.05, cam_at(shots[-2], sh["start"] - 0.05), (W, H))
        return finish(endcard(_FREEZE["h"].copy(), tt, sh, W, H), tt)
    fr = scene(tt, cam_at(sh, tt), (W, H))
    if tt < 3.0:
        a_ = int(255 * min(1, (3.0 - tt) / 0.3)); d = ImageDraw.Draw(fr, "RGBA")
        d.rounded_rectangle([W / 2 - 460, 40, W / 2 + 460, 150], 30, fill=(20, 12, 8, int(a_ * 0.8)))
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
        if "v" not in _FREEZE: _FREEZE["v"] = scene(sh["start"] - 0.05, vcam(shots[-2], sh["start"] - 0.05), (1080, 1920))
        return endcard(_FREEZE["v"].copy(), tt, sh, 1080, 1920)
    fr = scene(tt, vcam(sh, tt), (1080, 1920))
    fr = ImageChops.multiply(fr, VIGV)
    if tt < 3.0:
        a_ = int(255 * min(1, (3.0 - tt) / 0.3)); d = ImageDraw.Draw(fr, "RGBA")
        d.rounded_rectangle([110, 240, 970, 440], 40, fill=(20, 12, 8, int(a_ * 0.75)))
        lzt(fr, 540, 340, HOOK, int(92 * popk(tt, 0.0, 0.25)) or 92, (255, 214, 90), alpha=a_)
    sub_chunk(fr, tt, 530, 600, 76, maxw=940)
    return fr

def tone(f, dur, amp, decay=3.0):
    d_ = np.arange(int(SR * dur)) / SR; return (np.sin(2 * np.pi * f * d_) * np.exp(-d_ * decay) * amp).astype(np.float32)
def build_audio(path="mix.wav"):
    n = int(TOTAL * SR) + SR * 2; buf = np.zeros(n, dtype=np.float32); r = np.random.default_rng(21)
    mix_into(buf, lowpass(r.normal(0, 1, n).astype(np.float32), 400) * 0.02, 0, 1.0)            # night street air
    for i in range(int(WAKE * 2.2)):                                                              # footsteps (frame 1 = sound)
        mix_into(buf, lowpass(r.normal(0, 1, int(SR * 0.05)).astype(np.float32), 900) * np.exp(-np.arange(int(SR * 0.05)) / SR * 70) * 0.25, 0.05 + i * 0.45, 1.0)
    mix_into(buf, SFXF["bark"], BARK - 3.75, 0.8)                                                 # growl → bark peak at BARK
    mix_into(buf, SFXF["gasp"] * 0.6, T("L3_aziza") - 0.15, 1.0)
    mix_into(buf, SFXF["whoosh"] * 0.5, FLY[0], 1.0)
    mix_into(buf, SFXF["bonk"], HIT - 0.05, 1.0)
    mix_into(buf, SFXF["whoosh"] * 0.3, RUN, 1.0)
    mix_into(buf, tone(330, 0.5, 0.12, 4) + tone(311, 0.5, 0.1, 4), DOGCU, 1.0)                    # «huh?» sting
    mix_into(buf, tone(294, 0.5, 0.12, 4) + tone(277, 0.5, 0.1, 4), AZCU, 1.0)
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
        print("WAKE", round(WAKE, 2), "BARK", round(BARK, 2), "HIT", round(HIT, 2), "PUNCH", round(PUNCH, 2), "DOGCU", round(DOGCU, 2), "LAUGH", round(LAUGH, 2))
    elif sys.argv[1:2] == ["part"]:
        i, n = int(sys.argv[2]), int(sys.argv[3]); a = round(TOTAL * i / n * FPS) / FPS; b = round(TOTAL * (i + 1) / n * FPS) / FPS
        render(f"h_{i}.mp4", f"v_{i}.mp4", None, a, b)
    elif sys.argv[1:2] == ["audio"]: build_audio()
