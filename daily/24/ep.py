# «يوميات شطة وزلطة» — «على اليمين» (daily/24, 2/12) — the owner's joke & staging (14:29–14:45):
# lobby, morning. Shatta, Zalata, Tota on the left; the men (البواب، الباشا، فهمي، عبده) in the middle.
# Shatta: «يا جماعة… سؤال صريح!» → Zalata: «اللي بيخاف من مراته… يقف على اليمين!» → every man runs to the right
# (no lines — Pasha fastest, Abdo late and hopping) except the doorman → one-second silence, everyone stares →
# Shatta: «يا سلام! يعني إنت يا فالح… مش خايف من مراتك؟!» → البواب, calm: «لأ… أصل عزيزة قالتلي: إوعى تتحرّك
# من مكانك!» → audience laugh (sound only) → Aziza appears in the upstairs window and just looks at him (no words) → end.
import sys; sys.path.insert(0, next(str(p / "s1e1") for p in __import__("pathlib").Path(__file__).resolve().parents if (p / "s1e1" / "paths.py").is_file())); from paths import ROOT, DELIVERY
exec(open(ROOT + "/trend/01/kit.py", encoding="utf-8").read())
from PIL import ImageFont
os.chdir(ROOT + "/daily/24")
SERIES = "يوميات شطة وزلطة"; EPT = "على اليمين"
LZ = ROOT + "/brand/fonts/Lalezar-Regular.ttf"
SFXF = {n: load_audio(f"sfx/{n}.mp3") for n in ("whoosh", "gasp")}
KEYS = ["S1_shatta", "Z1_zalata", "S2_shatta", "B1_bawwab", "GROUP"]
SUB = {"S1_shatta": "يا جماعة… سؤال صريح!", "Z1_zalata": "اللي بيخاف من مراته… يقف على اليمين!",
       "S2_shatta": "يا سلام! يعني إنت يا فالح… مش خايف من مراتك؟!", "B1_bawwab": "لأ… أصل عزيزة قالتلي: إوعى تتحرّك من مكانك!", "GROUP": ""}
CHUNKS = {"S1_shatta": [(0.0, "يا جماعة…", "جماعة"), (1.0, "سؤال صريح!", "صريح")],
          "Z1_zalata": [(0.0, "اللي بيخاف من مراته…", "بيخاف"), (1.66, "يقف على اليمين!", "اليمين")],
          "S2_shatta": [(0.0, "يا سلام!", "سلام"), (1.36, "يعني إنت يا فالح…", "فالح"), (2.84, "مش خايف من مراتك؟!", "خايف")],
          "B1_bawwab": [(0.0, "لأ…", "لأ"), (0.68, "أصل عزيزة قالتلي:", "عزيزة"), (1.96, "إوعى تتحرّك من مكانك!", "إوعى تتحرّك")]}
WHO = {"S1_shatta": "shatta", "Z1_zalata": "zalata", "S2_shatta": "shatta", "B1_bawwab": "bondo2", "GROUP": "-"}
NAME = {"bondo2": ("بندق", (230, 170, 110)), "shatta": ("شطة", (255, 120, 90)), "zalata": ("زلطة", (140, 220, 120))}
EXPR = {"S1_shatta": "smug", "Z1_zalata": "smug", "S2_shatta": "shock", "B1_bawwab": "flat", "GROUP": "laugh"}
load_lines(KEYS)
def tinted(img, lvl=1.0, tint=(255, 255, 255)):
    return ImageChops.multiply(ImageEnhance.Brightness(img).enhance(lvl), Image.new("RGB", img.size, tint))
BG = {"lobby": tinted(_ld(ROOT + "/s1e10/bg/morning.png"), 1.12, (255, 250, 240))}       # fixed location, morning
CTINT = {"lobby": (255, 246, 232)}
def W2S(cam, x, y): x0, y0, z = cam; return (x - x0) * z, (y - y0) * z

# ---- fixed geometry (1920×1080 world)
FY = 1050; FS = 1.62
POS = {"tota": (170, FY - 6, FS * 0.95), "shatta": (380, FY, FS), "zalata": (590, FY, FS),
       "bondo2": (930, FY, FS), "pasha": (1110, FY, FS), "fahmy": (1270, FY, FS), "abdo": (1430, FY, FS)}
RIGHT = {"pasha": (1820, FY - 10, FS), "fahmy": (1700, FY + 4, FS), "abdo": (1585, FY + 12, FS)}   # squeezed by the stairs
WIN = (1196, 0, 1290, 150)                                         # upstairs window (top-right of the lobby picture)

# ---------------- timeline ----------------
lines.clear(); shots.clear(); sfx.clear(); shakes.clear()
C_ = lambda cx, cy, z: (cx, cy, z)
t = say(0.35, "S1_shatta") + 0.05
shot("lobby", 0.0, t, C_(700, 620, 1.35), C_(520, 640, 1.7), v=(C_(470, 700, 2.3), C_(420, 720, 2.6)))
s = t; t = say(t + 0.05, "Z1_zalata") + 0.1
shot("lobby", s, t, C_(620, 680, 2.0), C_(600, 690, 2.2), tin="whipl", v=(C_(600, 720, 2.5), C_(595, 730, 2.7)))
RUN = (t, t + 2.0)                                                  # the stampede to the right
shot("lobby", t, t + 2.0, C_(1100, 600, 1.12), C_(1240, 600, 1.12), tin="whip", v=(C_(1150, 700, 1.8), C_(1700, 700, 1.8)))
shakes.append((t + 0.15, 6))
t += 2.0; STARE = (t, t + 1.3)                                      # silence: he alone, everybody looks at him
shot("lobby", t, t + 1.3, C_(930, 640, 1.4), C_(930, 660, 2.3), ease="crash", tin="zoom", v=(C_(930, 720, 2.1), C_(930, 730, 2.9)))
t += 1.3; s = t; t = say(t + 0.05, "S2_shatta") + 0.1
shot("lobby", s, t, C_(480, 680, 1.9), C_(470, 690, 2.1), tin="whipl", v=(C_(400, 730, 2.5), C_(390, 740, 2.7)))
s = t; t = say(t + 0.3, "B1_bawwab") + 0.15
shot("lobby", s, t, C_(930, 700, 2.4), C_(930, 705, 2.75), tin="whip", v=(C_(930, 760, 2.8), C_(930, 770, 3.1)))
LAUGH = t - 0.1; say(LAUGH, "GROUP"); LU = DUR["GROUP"]
WININ = t; LOOKUP = t + 1.2                                         # Aziza slides into the window and stares
shot("lobby", t, t + 2.2, C_(1243, 95, 4.2), C_(1243, 100, 4.6), tin="whip", v=(C_(1243, 110, 5.4), C_(1243, 110, 5.8)))
t += 2.2
shot("lobby", t, t + 1.4, C_(930, 690, 2.6), C_(930, 690, 2.9), ease="crash", tin="whipl", v=(C_(930, 760, 3.0), C_(930, 760, 3.2)))
t += 1.4
shot("end", t, t + 2.8, None, v=None); t += 2.8
TOTAL = t

def popk(tt, t0, d=0.22):
    u = kk(tt, t0, t0 + d); return 0 if u <= 0 else (1 + 0.25 * math.sin(u * math.pi)) if u < 1 else 1
def lp3(a, b, u): return tuple(lerp(x, y, u) for x, y in zip(a, b))

# ---------------- cast ----------------
# entries: who, x, y, s, look, arms, held, walk, expr, jumpy
def cast(tt):
    C = []
    spk = line_at(tt)[0]
    stare = tt >= STARE[0]
    for who in ("tota", "shatta", "zalata"):
        x, y, s = POS[who]
        look = 1
        arms = "down"; e = "neutral"
        if tt < RUN[0]: e = "smug" if who != "tota" else "happy"
        elif tt < STARE[0]: e = "laugh" if who == "tota" else "happy"
        else: e = "shock" if who != "tota" else "gasp"
        if who == "shatta" and spk == "S2_shatta": arms = "point"
        if tt >= LAUGH: e = "laugh" if who == "tota" else "happy"
        C.append((who, x, y, s, look, arms, None, None, e, 0))
    # the men
    for i, who in enumerate(("pasha", "fahmy", "abdo")):
        a = POS[who]; b = RIGHT[who]
        st = RUN[0] + {"pasha": 0.0, "fahmy": 0.15, "abdo": 0.55}[who]
        en = st + {"pasha": 0.7, "fahmy": 1.0, "abdo": 1.15}[who]
        u = ease(kk(tt, st, en)); x, y, s = lp3(a, b, u)
        moving = st <= tt < en
        look = -1 if (stare or tt < RUN[0]) else 1
        e = "neutral"
        if tt < RUN[0]: e = "neutral" if spk != "Z1_zalata" else "scared"
        elif tt < STARE[0]: e = "scared"
        else: e = "shock"
        if tt >= LAUGH: e = "flat"
        jumpy = 0
        if who == "abdo" and moving: jumpy = abs(math.sin((tt - st) * 11)) * 40       # hopping, late
        C.append((who, x, y - jumpy, s, look, "scared" if moving else "down", None, tt * 12 if moving else None, e, 0))
    # the doorman: never moves
    x, y, s = POS["bondo2"]
    look = 1 if tt < RUN[0] else 1
    e = "neutral"
    if RUN[0] <= tt < STARE[0]: e = "flat"
    elif tt >= STARE[0]: e = "flat"
    if tt >= LAUGH: e = "flat"
    look = -1 if (STARE[0] <= tt < T("B1_bawwab")) else (0 if tt >= LAUGH else look)
    C.append(("bondo2", x, y, s, look, "down", None, None, e, 0))
    return C

def person(lay, cam, who, x, y, s, tt, expr, look=0, arms="down", held=None, walk=None):
    k, lt = line_at(tt); talking = k is not None and WHO.get(k) == who
    if talking: expr = expr_of(k, lt)
    mouth = float(ENV[k][min(int(lt * FPS) + 2, len(ENV[k]) - 1)]) if talking else 0.0
    blink = ((tt + len(who) * 0.37) % 3.6) < 0.11 and expr not in ("sleepy", "laugh", "shock", "shout", "gasp")
    if talking and arms == "down" and walk is None: arms = "talk"
    lean = 0.0 if (talking or walk is not None) else math.sin(tt * 1.7 + len(who)) * 0.04
    X, Y_ = W2S(cam, x, y); S = s * cam[2]
    draw_char(P(lay), who, X, Y_, S, expr, mouth, look, blink, arms, tt, None, lean, walk)
def expr_of(k, lt): return EXPR.get(k, "neutral")

def aziza_window(img, cam, tt):
    """Aziza rises into the upstairs window (clipped to the window frame) and stares down at him. No words."""
    if tt < WININ: return
    u = ease(kk(tt, WININ + 0.25, WININ + 0.9))
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    x0, y0, x1, y1 = WIN
    cx = (x0 + x1) / 2; feet = lerp(y1 + 300, y1 + 75, u)
    X, Y_ = W2S(cam, cx, feet); S = 0.6 * cam[2]
    e = "flat" if tt < LOOKUP else "angry"
    draw_char(P(lay), "aziza", X, Y_, S, e, 0.0, -1, False, "hips" if tt >= LOOKUP else "down", tt, None, 0.0, None)
    a = W2S(cam, x0 + 6, y0); b = W2S(cam, x1 - 6, y1 - 4)
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rectangle([a[0] * SS, a[1] * SS, b[0] * SS, b[1] * SS], fill=255)
    lay.putalpha(ImageChops.multiply(lay.getchannel("A"), m))
    lay = tint_layer(lay, CTINT["lobby"], 0.85)
    img.paste(lay, (0, 0), lay)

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

def scene(tt, cam, size, set_="lobby"):
    Wd, Hd = size; x0, y0, z = cam
    box = (x0, y0, x0 + Wd / z, y0 + Hd / z)
    img = BG[set_].resize((int(Wd * SS), int(Hd * SS)), Image.BICUBIC, box=box)
    if z > 2.4 and not (WININ <= tt < WININ + 2.2): img = img.filter(ImageFilter.GaussianBlur(min(2.5, (z - 2.3) * 1.4)))
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    for who, x, y, s, look, arms, held, walk, e, _ in sorted(cast(tt), key=lambda c: c[2]):
        person(lay, cam, who, x, y, s, tt, e, look, arms, held, walk)
    lay = tint_layer(lay, CTINT[set_], 0.85)
    img.paste(lay, (0, 0), lay)
    aziza_window(img, cam, tt)
    fr = img.resize((Wd, Hd), Image.LANCZOS)
    if STARE[0] + 0.15 <= tt < STARE[1]:                          # the silent stare
        c = W2S(cam, POS["bondo2"][0], FY - 400); lzt(fr, c[0], c[1], "…", int(60 * z / 2.3 * popk(tt, STARE[0] + 0.15, 0.2)) or 1, (255, 214, 60))
    return fr

def endcard(fr, tt, sh, Wd, Hd):
    k = kk(tt, sh["start"], sh["start"] + 0.4)
    fr = ImageEnhance.Brightness(fr).enhance(1 - 0.55 * k).filter(ImageFilter.GaussianBlur(6 * k))
    sc = popk(tt, sh["start"] + 0.1, 0.3); vert = Hd > Wd
    if sc > 0:
        lzt(fr, Wd / 2, Hd * (0.33 if vert else 0.28), "ابعتها لصاحبك", int((120 if vert else 112) * sc), (255, 214, 90))
        lzt(fr, Wd / 2, Hd * (0.33 if vert else 0.28) + (130 if vert else 115), "اللي بيخاف من مراته", int((96 if vert else 88) * sc), (255, 255, 255))
    if tt >= sh["start"] + 0.5:
        logo(fr, Wd / 2, Hd * (0.58 if vert else 0.66), 130); text(fr, Wd / 2, Hd * (0.58 if vert else 0.66) + 140, "@shattawzalata", 52, (255, 214, 90))
    return fr

_src = open(ROOT + "/brand/pro.py", encoding="utf-8").read()
exec(_src[_src.index("CHILI = "):_src.index("def radial")])
os.chdir(ROOT + "/daily/24")

def subtitle(img, tt): sub_chunk(img, tt, W / 2, H - 230, 64)
HOOK = "مين بيخاف من مراته؟"
_FREEZE = {}
def frame(tt):
    sh = shot_at(tt)
    if sh["set"] == "end":
        if "h" not in _FREEZE: _FREEZE["h"] = scene(sh["start"] - 0.05, cam_at(shots[-2], sh["start"] - 0.05), (W, H))
        return finish(endcard(_FREEZE["h"].copy(), tt, sh, W, H), tt)
    fr = scene(tt, cam_at(sh, tt), (W, H))
    if tt < 3.0:
        a_ = int(255 * min(1, (3.0 - tt) / 0.3)); d = ImageDraw.Draw(fr, "RGBA")
        d.rounded_rectangle([W / 2 - 430, 40, W / 2 + 430, 150], 30, fill=(20, 12, 8, int(a_ * 0.8)))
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
        d.rounded_rectangle([100, 240, 980, 440], 40, fill=(20, 12, 8, int(a_ * 0.75)))
        lzt(fr, 540, 340, HOOK, int(96 * popk(tt, 0.0, 0.25)) or 96, (255, 214, 90), alpha=a_)
    sub_chunk(fr, tt, 530, 600, 76, maxw=940)
    return fr

def tone(f, dur, amp, decay=3.0):
    d_ = np.arange(int(SR * dur)) / SR; return (np.sin(2 * np.pi * f * d_) * np.exp(-d_ * decay) * amp).astype(np.float32)
def build_audio(path="mix.wav"):
    n = int(TOTAL * SR) + SR * 2; buf = np.zeros(n, dtype=np.float32); r = np.random.default_rng(24)
    mix_into(buf, lowpass(r.normal(0, 1, n).astype(np.float32), 300) * 0.012, 0, 1.0)            # room tone
    steps = []                                                       # the stampede: fast running steps
    for who, st, en, rate in (("pasha", 0.0, 0.7, 0.11), ("fahmy", 0.15, 1.15, 0.14), ("abdo", 0.55, 1.7, 0.18)):
        tt = RUN[0] + st
        while tt < RUN[0] + en: steps.append(tt); tt += rate
    for t0 in steps:
        mix_into(buf, lowpass(r.normal(0, 1, int(SR * 0.05)).astype(np.float32), 1100) * np.exp(-np.arange(int(SR * 0.05)) / SR * 70) * 0.26, t0, 1.0)
    mix_into(buf, SFXF["whoosh"] * 0.45, RUN[0] - 0.08, 1.0)
    mix_into(buf, SFXF["gasp"] * 0.35, STARE[0] + 0.05, 1.0)
    for t0 in (T("Z1_zalata"), T("S2_shatta"), T("B1_bawwab"), WININ, WININ + 2.2): mix_into(buf, SFXF["whoosh"] * 0.22, t0 - 0.12, 1.0)
    mix_into(buf, tone(330, 0.5, 0.12, 4) + tone(311, 0.5, 0.1, 4), WININ + 1.0, 1.0)        # «uh-oh» sting when she stares
    for k_, f in enumerate((784, 988, 1175, 1568)): mix_into(buf, tone(f, 0.4, 0.14, 6), TOTAL - 2.7 + k_ * 0.09, 1.0)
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
