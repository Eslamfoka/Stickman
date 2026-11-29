# «يوميات بندق وعزيزة» — «بندق جوزي» (daily/23, 29/11) — the owner's idea & staging (15:40/15:43):
# Aziza and Sawsan sit together in Aziza's room (canonical bandaq_room, day, lights on). Sawsan: «إيديكي ناعمين أوي يا
# عزيزة! إزاي كده؟» — «أنا بستخدم بندق… لغسيل المواعين.» — «بندق؟ ده مسحوق جديد؟» — «لأ… بندق جوزي!»
# → whip-pan to Bandaq at the sink (apron, foam, dishes) → Sawsan lifts her phone: we see her LIVE screen — Bandaq washing,
# viewers climbing, hearts and comments — with the audience laugh (sound only; no spoken «لايف», per the owner) → end card.
import sys; sys.path.insert(0, next(str(p / "s1e1") for p in __import__("pathlib").Path(__file__).resolve().parents if (p / "s1e1" / "paths.py").is_file())); from paths import ROOT, DELIVERY
exec(open(ROOT + "/trend/01/kit.py", encoding="utf-8").read())
from PIL import ImageFont
os.chdir(ROOT + "/daily/23")
SERIES = "يوميات شطة وزلطة"; EPT = "بندق جوزي"
LZ = ROOT + "/brand/fonts/Lalezar-Regular.ttf"
SFXF = {n: load_audio(f"sfx/{n}.mp3") for n in ("whoosh", "gasp")}
KEYS = ["L1_sawsan", "L2_aziza", "L3_sawsan", "L4_aziza", "GROUP"]
SUB = {"L1_sawsan": "إيديكي ناعمين أوي يا عزيزة! إزاي كده؟", "L2_aziza": "أنا بستخدم بندق… لغسيل المواعين.",
       "L3_sawsan": "بندق؟ ده مسحوق جديد؟", "L4_aziza": "لأ… بندق جوزي!", "GROUP": ""}
CHUNKS = {"L1_sawsan": [(0.0, "إيديكي ناعمين أوي يا عزيزة!", "ناعمين"), (2.4, "إزاي كده؟", "إزاي")],
          "L2_aziza": [(0.0, "أنا بستخدم بندق…", "بندق"), (1.7, "لغسيل المواعين.", "المواعين")],
          "L3_sawsan": [(0.0, "بندق؟", "بندق"), (1.0, "ده مسحوق جديد؟", "مسحوق جديد")],
          "L4_aziza": [(0.0, "لأ…", "لأ"), (0.9, "بندق جوزي!", "جوزي")]}
WHO = {"L1_sawsan": "sawsan", "L2_aziza": "aziza", "L3_sawsan": "sawsan", "L4_aziza": "aziza", "GROUP": "-"}
NAME = {"bondo2": ("بندق", (230, 170, 110)), "aziza": ("عزيزة", (255, 110, 170)), "sawsan": ("سوسن", (255, 170, 80))}
EXPR = {"L1_sawsan": "happy", "L2_aziza": "smug", "L3_sawsan": "shock", "L4_aziza": "smug", "GROUP": "laugh"}
load_lines(KEYS)
exec(open("helpers.py", encoding="utf-8").read())
SOF = (150, 62, 58, 255); SOF_D = (112, 42, 40, 255); SOF_L = (178, 84, 76, 255)
ROOMIMG = ImageEnhance.Brightness(_ld(ROOT + "/daily/bg/bandaq_room.png")).enhance(0.92)
def W2S(cam, x, y): x0, y0, z = cam; return (x - x0) * z, (y - y0) * z
SOFA = (560, 1370, 800); RFEET = 1060
SWS = (850, 800, 1.8); AZS = (1130, 800, 1.8)                    # Sawsan left seat, Aziza right seat
SINK = (1580, 1920, 875)                                         # kitchen corner counter drawn in code (right wall)
BDK = (1760, RFEET, 2.2)                                         # Bandaq at the sink, facing the room (3/4 front)

# ---------------- timeline ----------------
lines.clear(); shots.clear(); sfx.clear(); shakes.clear()
C_ = lambda cx, cy, z: (cx, cy, z)
t = say(0.35, "L1_sawsan") + 0.1
shot("room", 0.0, t, C_(960, 600, 1.38), C_(990, 610, 1.5), v=(C_(990, 690, 2.4), C_(990, 690, 2.5)))
s = t; t = say(t + 0.05, "L2_aziza") + 0.1
shot("room", s, t, C_(1130, 610, 2.4), C_(1130, 615, 2.55), tin="whip", v=(C_(1130, 650, 3.0), C_(1130, 655, 3.15)))
s = t; t = say(t + 0.05, "L3_sawsan") + 0.1
shot("room", s, t, C_(850, 610, 2.4), C_(850, 615, 2.6), tin="whipl", v=(C_(850, 650, 3.0), C_(850, 655, 3.2)), ease="crash")
s = t; t = say(t + 0.05, "L4_aziza") + 0.05; JOZI = T("L4_aziza") + 0.9
shot("room", s, t, C_(1130, 610, 2.5), C_(1130, 610, 2.8), tin="whip", v=(C_(1130, 650, 3.1), C_(1130, 655, 3.4)))
REVEAL = t; shot("room", t, t + 2.6, C_(1740, 640, 2.3), C_(1740, 650, 2.45), tin="whip", v=(C_(1740, 700, 2.7), C_(1740, 700, 2.85)))
t += 2.6; PHONE = t                                               # Sawsan lifts the phone (her shot), then the LIVE screen
shot("room", t, t + 0.9, C_(900, 640, 2.2), C_(900, 640, 2.35), tin="whipl", v=(C_(880, 690, 2.8), C_(880, 690, 2.9)))
t += 0.9; LIVE = t; LAUGH = t + 0.6; say(LAUGH, "GROUP"); LU = min(3.0, DUR["GROUP"])
shot("live", t, t + 4.4, None, v=None, tin="zoom")
t += 4.4; shot("end", t, t + 2.6, None, v=None); t += 2.6
TOTAL = t

COMMENTS = ["عايزة بندق زي ده!", "فين أشتري بندق؟", "بندق: المسحوق الأصلي", "عزيزة كسبت!", "جوزي محتاج يتعلم"]   # rule 9: no «ههههه» text; no emoji (font)

def scrub_xy(tt):
    return math.sin(tt * 7) * 22, abs(math.sin(tt * 7)) * 10

def cast(tt):
    C = []
    # who, x, y, s, look, arms, held, walk, sit, expr
    se = "happy" if tt < T("L3_sawsan") else ("shock" if tt < JOZI else "gasp")
    if tt >= PHONE: se = "happy"
    sarms, sheld = ("point", "phone") if tt >= PHONE else ("talk" if line_at(tt)[0] in ("L1_sawsan", "L3_sawsan") else "down", None)
    C.append(("sawsan", *SWS, 1, sarms, sheld, None, 1, se))
    ae = "smug" if tt >= T("L2_aziza") else "happy"
    C.append(("aziza", *AZS, -1, "hips" if tt >= T("L2_aziza") + 0.2 else "down", None, None, 1, ae))
    C.append(("bondo2", *BDK, -1, "hold", None, None, 0, "flat"))
    return C

def person(lay, cam, who, x, y, s, tt, expr, look=0, arms="down", held=None, walk=None, sit=0):
    k, lt = line_at(tt); talking = k is not None and WHO.get(k) == who
    if talking: expr = expr_of(k, lt)
    mouth = float(ENV[k][min(int(lt * FPS) + 2, len(ENV[k]) - 1)]) if talking else 0.0
    blink = ((tt + len(who) * 0.37) % 3.6) < 0.11 and expr not in ("laugh", "shock", "gasp")
    lean = 0.0 if talking else math.sin(tt * 1.7 + len(who)) * 0.04
    if who == "bondo2": lean = math.sin(tt * 7) * 0.08                    # scrubbing rhythm
    X, Y_ = W2S(cam, x, y); S = s * cam[2]
    draw_char(P(lay), who, X, Y_, S, expr, mouth, look, blink, arms, tt, held, lean, walk, sit=sit)

def sink_back(p, cam):
    """wall tiles + tap behind the counter (drawn before Bandaq)"""
    z = cam[2]; x0, x1, top = SINK
    a = W2S(cam, x0, top - 260); b = W2S(cam, x1, top); p.rect(a[0], a[1], b[0], b[1], (225, 232, 228, 255), INK, 2 * z)
    for i in range(1, 6):
        q0 = W2S(cam, x0, top - 260 + i * 52); q1 = W2S(cam, x1, top - 260 + i * 52); p.line([q0, q1], (180, 195, 190, 255), 1.5 * z)
    for i in range(1, 7):
        q0 = W2S(cam, x0 + i * 52, top - 260); q1 = W2S(cam, x0 + i * 52, top); p.line([q0, q1], (180, 195, 190, 255), 1.5 * z)
    tp = W2S(cam, 1760, top - 120); p.line([tp, (tp[0], tp[1] - 30 * z), (tp[0] - 40 * z, tp[1] - 30 * z), (tp[0] - 40 * z, tp[1] + 10 * z)], (170, 175, 185, 255), 7 * z)
def sink_front(p, cam, tt):
    """the counter + basin in front of him, foam, a plate stack, a dripping rack"""
    z = cam[2]; x0, x1, top = SINK
    a = W2S(cam, x0 - 10, top); b = W2S(cam, x1, RFEET); p.rect(a[0], a[1], b[0], b[1], (196, 150, 100, 255), INK, 3 * z)
    a = W2S(cam, x0 - 20, top - 14); b = W2S(cam, x1, top + 10); p.rect(a[0], a[1], b[0], b[1], (230, 225, 215, 255), INK, 3 * z)
    for xx in (x0 + 40, x0 + 190):
        a = W2S(cam, xx, top + 50); b = W2S(cam, xx + 120, RFEET - 30); p.rect(a[0], a[1], b[0], b[1], (210, 168, 118, 255), INK, 2 * z, 4 * z)
    # foam bubbles over the basin, bobbing
    for i in range(14):
        r_ = np.random.default_rng(i); bx = 1660 + r_.uniform(0, 210); by = top - 12 - r_.uniform(0, 34) - math.sin(tt * 3 + i) * 4
        rr = r_.uniform(8, 18); q = W2S(cam, bx, by); p.ell(q[0], q[1], rr * z, rr * z, (250, 252, 255, 255), (160, 190, 220, 255), 1.5 * z)
    # plate stack on the counter
    for i in range(5):
        q = W2S(cam, 1610, top - 18 - i * 9); p.ell(q[0], q[1], 34 * z, 7 * z, (245, 245, 250, 255), INK, 1.5 * z)
    # sponge in his hand (moves with the scrub)
    dx, dy = scrub_xy(tt); q = W2S(cam, BDK[0] - 40 + dx, top - 30 - dy)
    p.rect(q[0] - 16 * z, q[1] - 10 * z, q[0] + 16 * z, q[1] + 10 * z, (250, 215, 60, 255), INK, 2 * z, 3 * z)
    pl = W2S(cam, BDK[0] - 40 + dx * 0.6, top - 36); p.ell(pl[0], pl[1], 40 * z, 10 * z, (240, 240, 248, 255), INK, 2 * z)

def apron(p, cam):
    z = cam[2]; x, y, s = BDK; S = s * CH["bondo2"]["scale"]
    a = W2S(cam, x - 28 * S, y - 128 * S); b = W2S(cam, x + 28 * S, y - 62 * S)
    p.rect(a[0], a[1], b[0], b[1], (120, 200, 230, 255), INK, 2 * z, 6 * z)
    c = W2S(cam, x - 6 * S, y - 110 * S); p.ell(c[0], c[1], 6 * z, 6 * z, (255, 120, 160, 255), None)

def bubbles_rise(fr, cam, tt):
    d = ImageDraw.Draw(fr, "RGBA"); z = cam[2]
    for i in range(10):
        u = (tt * 0.4 + i / 10) % 1.0; x = 1690 + (i * 37) % 200 + math.sin(tt * 2 + i) * 10; y = SINK[2] - 40 - u * 260
        q = W2S(cam, x, y); r = (6 + i % 4 * 2) * z
        d.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], outline=(200, 230, 255, int(220 * (1 - u))), width=max(1, int(2 * z)))

def scene(tt, cam, size):
    Wd, Hd = size; x0, y0, z = cam
    box = (x0, y0, x0 + Wd / z, y0 + Hd / z)
    img = ROOMIMG.resize((int(Wd * SS), int(Hd * SS)), Image.BICUBIC, box=box)
    if z > 2.2: img = img.filter(ImageFilter.GaussianBlur(min(2.2, (z - 2.1) * 1.2)))
    pl = Image.new("RGBA", img.size, (0, 0, 0, 0)); p = P(pl)
    sink_back(p, cam); sofa_back(p, cam)
    C = cast(tt)
    for who, x, y, s, look, arms, held, walk, sit, e in C:
        if sit: person(pl, cam, who, x, y, s, tt, e, look, arms, held, walk, sit)
    sofa_front(p, cam)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    for who, x, y, s, look, arms, held, walk, sit, e in C:
        if not sit: person(lay, cam, who, x, y, s, tt, e, look, arms, held, walk, sit)
    q = P(lay); apron(q, cam); sink_front(q, cam, tt)
    pl = tint_layer(pl, (255, 236, 205)); lay = tint_layer(lay, (255, 236, 205))
    img.paste(pl, (0, 0), pl); img.paste(lay, (0, 0), lay)
    fr = img.resize((Wd, Hd), Image.LANCZOS)
    bubbles_rise(fr, cam, tt)
    if REVEAL <= tt < REVEAL + 1.0:                                  # «!» — the reveal sting on Bandaq
        c = W2S(cam, BDK[0], BDK[1] - 300 * BDK[2] / 1.0 * 0.95); lzt(fr, c[0], c[1] + 40, "!", int(90 * popk(tt, REVEAL + 0.1, 0.2)) or 1, (255, 214, 60))
    return fr

_LIVEBG = {}
def live_screen(tt, Wd, Hd):
    """Sawsan's phone, full frame: her LIVE of Bandaq washing the dishes — viewers climb to a million, hearts, comments"""
    vert = Hd > Wd; u = tt - LIVE
    bg = Image.new("RGB", (Wd, Hd), (24, 18, 22))
    pw, ph = (int(Wd * 0.86), int(Hd * 0.86)) if vert else (int(Hd * 0.92 * 9 / 16), int(Hd * 0.92))
    px, py = (Wd - pw) // 2, (Hd - ph) // 2
    zz = max(2.4, pw / 1920 * 1.02, ph / 1080 * 1.02)
    cx0 = min(max(BDK[0] - 40 - pw / 2 / zz, 0), 1920 - pw / zz); cy0 = min(max(BDK[1] - 380 - ph / 2 / zz, 0), 1080 - ph / zz)
    inner = scene(tt, (cx0, cy0, zz), (pw, ph))
    bg.paste(inner, (px, py))
    d = ImageDraw.Draw(bg, "RGBA")
    d.rounded_rectangle([px - 18, py - 18, px + pw + 18, py + ph + 18], 46, outline=(10, 10, 12, 255), width=22)
    # LIVE badge + viewers
    s = pw / 680
    d.rounded_rectangle([px + 30 * s, py + 40 * s, px + 190 * s, py + 110 * s], int(16 * s), fill=(230, 30, 50, 255))
    ltr(bg, px + 110 * s, py + 75 * s, "LIVE", int(44 * s), (255, 255, 255), sw=0)
    n = int(1200 * (1 + (u ** 2.2) * 60)); n = min(n, 1000000)
    lab = "1M" if n >= 1000000 else (f"{n / 1000:.0f}K" if n >= 10000 else f"{n:,}")
    d.rounded_rectangle([px + 210 * s, py + 40 * s, px + 420 * s, py + 110 * s], int(16 * s), fill=(0, 0, 0, 150))
    ltr(bg, px + 315 * s, py + 75 * s, "👁 " + lab if False else lab, int(40 * s), (255, 255, 255), sw=0)
    lzt(bg, px + pw - 170 * s, py + 75 * s, "طنط سوسن", int(44 * s), (255, 255, 255))
    # hearts floating up on the right
    for i, (a, b, c) in enumerate(HEARTS):
        v = (u * (0.35 + 0.3 * b) + a) % 1
        x = px + pw - 80 * s + math.sin(v * 8 + i) * 30 * s; y = py + ph - 260 * s - v * 640 * s; r = (18 + 12 * c) * s
        col = [(255, 60, 90), (255, 160, 60), (255, 90, 200)][i % 3]; al = int(255 * (1 - v))
        d.ellipse([x - r, y - r, x, y], fill=col + (al,)); d.ellipse([x, y - r, x + r, y], fill=col + (al,)); d.polygon([(x - r, y - r / 2), (x + r, y - r / 2), (x, y + r)], fill=col + (al,))
    # comments, newest at the bottom
    shown = [c for i, c in enumerate(COMMENTS) if u >= 0.4 + i * 0.7]
    for j, c in enumerate(reversed(shown)):
        y = py + ph - 150 * s - j * 92 * s
        f = ImageFont.truetype(LZ, int(40 * s)); w_ = d.textlength(c, font=f, direction="rtl", language="ar")
        d.rounded_rectangle([px + pw - 40 * s - w_ - 50 * s, y - 36 * s, px + pw - 40 * s, y + 36 * s], int(30 * s), fill=(0, 0, 0, 150))
        d.text((px + pw - 65 * s, y), c, font=f, fill=(255, 255, 255, 255), anchor="rm", direction="rtl", language="ar")
    return bg

_src = open(ROOT + "/brand/pro.py", encoding="utf-8").read()
exec(_src[_src.index("CHILI = "):_src.index("def radial")])
os.chdir(ROOT + "/daily/23")
def subtitle(img, tt):
    if shot_at(tt)["set"] == "room": sub_chunk(img, tt, W / 2, H - 85, 64)
HOOK = "إيدها ناعمة… السر إيه؟!"
_FREEZE = {}
def frame(tt):
    sh = shot_at(tt)
    if sh["set"] == "end":
        if "h" not in _FREEZE: _FREEZE["h"] = live_screen(sh["start"] - 0.05, W, H)
        return finish(endcard(_FREEZE["h"].copy(), tt, sh, W, H), tt)
    if sh["set"] == "live": return finish(live_screen(tt, W, H), tt)
    fr = scene(tt, cam_at(sh, tt), (W, H))
    if tt < 3.0:
        a_ = int(255 * min(1, (3.0 - tt) / 0.3)); d = ImageDraw.Draw(fr, "RGBA")
        d.rounded_rectangle([W / 2 - 460, 40, W / 2 + 460, 150], 30, fill=(20, 12, 8, int(a_ * 0.8)))
        lzt(fr, W / 2, 95, HOOK, int(72 * popk(tt, 0.0, 0.25)) or 72, (255, 214, 90), alpha=a_)
    return finish(fr, tt)
VIGV = VIG.resize((1080, 1920))
def vertical(_base, tt):
    sh = shot_at(tt)
    if sh["set"] == "end":
        if "v" not in _FREEZE: _FREEZE["v"] = live_screen(sh["start"] - 0.05, 1080, 1920)
        return endcard(_FREEZE["v"].copy(), tt, sh, 1080, 1920)
    if sh["set"] == "live": return live_screen(tt, 1080, 1920)
    fr = scene(tt, vcam(sh, tt), (1080, 1920))
    fr = ImageChops.multiply(fr, VIGV)
    if tt < 3.0:
        a_ = int(255 * min(1, (3.0 - tt) / 0.3)); d = ImageDraw.Draw(fr, "RGBA")
        d.rounded_rectangle([90, 240, 990, 440], 40, fill=(20, 12, 8, int(a_ * 0.75)))
        lzt(fr, 540, 340, HOOK, int(84 * popk(tt, 0.0, 0.25)) or 84, (255, 214, 90), alpha=a_)
    sub_chunk(fr, tt, 530, 1560, 76, maxw=940)
    return fr

def build_audio(path="mix.wav"):
    n = int(TOTAL * SR) + SR * 2; buf = np.zeros(n, dtype=np.float32); r = np.random.default_rng(23)
    mix_into(buf, lowpass(r.normal(0, 1, n).astype(np.float32), 300) * 0.012, 0, 1.0)
    water = lowpass(r.normal(0, 1, int(SR * (TOTAL - REVEAL))).astype(np.float32), 2500) * 0.05      # running tap at the sink
    mix_into(buf, water * np.linspace(0.3, 1, len(water)).astype(np.float32), REVEAL - 0.1, 1.0)
    for i in range(int((TOTAL - REVEAL) * 3)):                                                       # dishes clinking
        mix_into(buf, tone(2400 + (i % 3) * 300, 0.12, 0.05, 30), REVEAL + 0.2 + i * 0.33, 1.0)
    mix_into(buf, SFXF["whoosh"] * 0.4, REVEAL - 0.12, 1.0); mix_into(buf, SFXF["whoosh"] * 0.3, PHONE - 0.1, 1.0)
    mix_into(buf, tone(880, 0.25, 0.12, 8) + tone(1320, 0.25, 0.1, 8), REVEAL + 0.1, 1.0)            # «ding!» reveal
    for i in range(8): mix_into(buf, tone(1500 + (i % 2) * 200, 0.08, 0.06, 40), LIVE + 0.4 + i * 0.45, 1.0)   # notification pops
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
