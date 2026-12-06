# «مين الكداب؟» القضية 21 — «جواب أم عزيزة» (from Krombo «برج أم أويي»; Islam's structure 06/12: Tota narrates like Krombo).
# Liar: ① البواب — he says «بالألف جنيه» although nobody said the amount (Aziza only said «فلوس»). Vertical 1080x1920 only.
# Places (fixed canon): Nana's living room (lit), Bandaq & Aziza's room, the lobby (mailboxes), the kids' bedroom (night, lamp).
import sys; sys.path.insert(0, next(str(p / "s1e1") for p in __import__("pathlib").Path(__file__).resolve().parents if (p / "s1e1" / "paths.py").is_file())); from paths import ROOT, DELIVERY
exec(open(ROOT + "/trend/01/kit.py", encoding="utf-8").read())
from PIL import ImageFont, ImageChops
from locations import loc
os.chdir(ROOT + "/kaddab/21")
LZ = ROOT + "/brand/fonts/Lalezar-Regular.ttf"
VW, VH = 1080, 1920
SFXF = {n: load_audio(f"sfx/{n}.mp3") for n in ("whoosh", "gasp")}
TXT = {"T0_tota": "حل القضية اللي فاتت… البواب! إيده اليمين في الجبس… إزاي مسك بيها الكرسي؟",
       "T1_tota": "خالتي عزيزة اتصلت بيّا… وهي بتعيّط!",
       "A1_aziza": "يا توتة! أمي بعتتلي جواب فيه فلوس… والجواب مفتوح… والفلوس راحت!",
       "T2_tota": "وأنا كنت شاكّة في واحد من التلاتة دول… البواب… وشطة… وزلطة.",
       "T3_tota": "لما سألت البواب… قال:",
       "B1_bawwab": "فلوس؟! أنا أسرق فلوس مراتي؟! وبعدين أنا هعمل إيه بالألف جنيه دول؟ أنا مش محتاج فلوس!",
       "T4_tota": "ولما سألت شطة… قال:",
       "S1_shatta": "إنتي بتبصيلي كده ليه؟!… أيوه نزلت عند الصندوق… بس كنت بجيب الكورة بتاعتي… وبس!",
       "T5_tota": "ولما سألت زلطة… قال:",
       "Z1_zalata": "أنا حاسبها بالقلم… لو كنت أنا… كان زمانك ملقيتيش الجواب أصلاً.",
       "T6_tota": "أنا والحاجة نعناعة… عرفنا مين اللي سرق الفلوس. لو إنتو كمان عرفتوا… قولوا هو مين في التعليقات!"}
KEYS = list(TXT)
WHO = {k: {"tota": "tota", "aziza": "aziza", "bawwab": "bondo2", "shatta": "shatta", "zalata": "zalata"}[k.split("_")[1]] for k in KEYS}
NAME = {"tota": ("توتة", (255, 150, 200)), "aziza": ("خالتي عزيزة", (255, 120, 180)), "bondo2": ("1 البواب", (230, 170, 110)),
        "shatta": ("2 شطة", (255, 140, 80)), "zalata": ("3 زلطة", (140, 220, 120))}
EXPR = {"T0_tota": "smug", "T1_tota": "scared", "A1_aziza": "scared", "T2_tota": "flat", "T3_tota": "neutral", "B1_bawwab": "angry",
        "T4_tota": "neutral", "S1_shatta": "scared", "T5_tota": "neutral", "Z1_zalata": "smug", "T6_tota": "happy"}
CHUNK = {k: [s.strip() for s in TXT[k].replace("…", "…|").replace("! ", "!|").replace("؟ ", "؟|").replace(". ", ".|").split("|") if s.strip()] for k in KEYS}
load_lines(KEYS)

def warm(img, lvl, tint): return ImageChops.multiply(ImageEnhance.Brightness(img).enhance(lvl), Image.new("RGB", img.size, tint))
BG = {"living": warm(loc("living"), 2.1, (255, 232, 205)),                 # Nana's living room, lamps on
      "bandaq": warm(_ld(ROOT + "/daily/bg/bandaq_room.png"), 0.95, (255, 242, 225)),
      "lobby": loc("lobby"),
      "bedroom": warm(loc("bedroom"), 1.35, (225, 228, 255))}            # night, desk lamp
def W2S(cam, x, y): x0, y0, z = cam; return (x - x0) * z, (y - y0) * z

# ---- staging per place (world 1920x1080) ----
S_ = 1.62
FY = 870
STAGE = {"living": {"tota": (760, FY, S_ * 1.05), "nana": (950, FY, S_)},
         "bandaq": {"bondo2": (900, FY, S_), "aziza": (1000, FY, S_)},
         "lobby": {"bondo2": (760, FY, S_), "shatta": (1020, FY, S_), "zalata": (1290, FY, S_)},
         "lobby1": {"shatta": (330, FY, S_)},
         "bedroom": {"zalata": (1150, FY, S_)}}

# ---------------- timeline ----------------
lines.clear(); shots.clear(); sfx.clear(); shakes.clear()
C_ = lambda cx, cy, z: (cx, cy, z)
def SH(set_, s, e, c0, c1=None, who=(), **kw): shot(set_, s, e, c0, c1, who=who, **kw)
t = 0.15
s = 0.0; t = say(t, "T0_tota") + 0.25                                          # previous answer: Bandaq's cast
SH("bandaq", s, t, C_(900, 1080, 2.0), C_(880, 1080, 2.75), who=("bondo2",), stage="bandaq")
T0E = t
s = t; t = say(t + 0.2, "T1_tota") + 0.15                                       # Tota gets the call (hook)
SH("living", s, t, C_(850, 1080, 2.6), C_(840, 1080, 2.8), who=("tota", "nana"), stage="living")
s = t; t = say(t + 0.1, "A1_aziza") + 0.25                                      # Aziza crying on the phone, empty envelope
SH("bandaq", s, t, C_(1000, 1080, 2.4), C_(1000, 1080, 2.9), who=("aziza",), stage="bandaq")
s = t; t = say(t + 0.15, "T2_tota") + 0.3                                       # the three suspects in the lobby (mailboxes)
T2S = s
SH("lobby", s, t, C_(560, 1080, 2.0), C_(1220, 1080, 2.0), who=("bondo2", "shatta", "zalata"), stage="lobby", ease="smooth")
for k1, k2, w in (("T3_tota", "B1_bawwab", "bondo2"), ("T4_tota", "S1_shatta", "shatta"), ("T5_tota", "Z1_zalata", "zalata")):
    s = t; t = say(t + 0.1, k1) + 0.1
    SH("living", s, t, C_(860, 1080, 2.6), C_(850, 1080, 2.75), who=("tota", "nana"), stage="living")
    s = t; t = say(t + 0.15, k2) + 0.35
    if w == "bondo2": SH("bandaq", s, t, C_(900, 1080, 2.5), C_(900, 1080, 2.85), who=("bondo2",), stage="bandaq")
    elif w == "shatta": SH("lobby", s, t, C_(300, 1080, 2.3), C_(320, 1080, 2.6), who=("shatta",), stage="lobby1")
    else: SH("bedroom", s, t, C_(1150, 1080, 2.5), C_(1150, 1080, 2.9), who=("zalata",), stage="bedroom")
s = t; t = say(t + 0.2, "T6_tota") + 0.4
SH("living", s, t, C_(880, 1080, 2.1), C_(840, 1080, 2.75), who=("tota", "nana"), stage="living", ease="smooth")
CARD = t
t = CARD + 4.2
shot("end", CARD, t, None)
TOTAL = t

# ---------------- props ----------------
def envelope(lay, cam, X, Y_, S, opened=True):
    p = P(lay)
    p.rect(X - 26 * S, Y_ - 17 * S, X + 26 * S, Y_ + 17 * S, (250, 248, 240, 255), INK, 2 * S, 2 * S)
    for i in range(7):                                                          # airmail border
        c = (220, 40, 50, 255) if i % 2 else (40, 80, 200, 255)
        xx = X - 24 * S + i * 8 * S; p.rect(xx, Y_ + 13 * S, xx + 5 * S, Y_ + 16 * S, c, None)
    if opened: p.poly([(X - 26 * S, Y_ - 17 * S), (X + 26 * S, Y_ - 17 * S), (X, Y_ - 40 * S)], (240, 236, 226, 255), INK, 2 * S)
    else: p.line([(X - 26 * S, Y_ - 17 * S), (X, Y_), (X + 26 * S, Y_ - 17 * S)], INK, 2 * S)

def cast(lay, cam, x, y, s):
    """Bandaq's RIGHT-arm plaster cast (continuity from case 20)."""
    z = cam[2]; S = s * z; X, Y_ = W2S(cam, x, y)
    sh = Y_ - 134 * S
    a = (X - 25 * S, sh + 22 * S); b = (X - 34 * S, sh + 74 * S)
    d = ImageDraw.Draw(lay); sx = SS
    for wdt, col in ((26, (25, 18, 12, 255)), (20, (248, 248, 244, 255))):
        d.line([(a[0] * sx, a[1] * sx), (b[0] * sx, b[1] * sx)], fill=col, width=int(wdt * S * sx))
        r = wdt * S * sx / 2
        for q in (a, b): d.ellipse([q[0] * sx - r, q[1] * sx - r, q[0] * sx + r, q[1] * sx + r], fill=col)
    d.line([((X - 20 * S) * sx, (sh + 4 * S) * sx), ((X + 18 * S) * sx, (sh + 70 * S) * sx)], fill=(70, 110, 170, 255), width=int(5 * S * sx))
    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 60 * S)

def person(lay, cam, who, x, y, s, tt, expr, look=0, arms="down", held=None):
    k, lt = line_at(tt); talking = k is not None and WHO.get(k) == who
    if talking: expr = EXPR[k]
    mouth = float(ENV[k][min(int(lt * FPS) + 2, len(ENV[k]) - 1)]) if talking else 0.0
    blink = ((tt + len(who) * 0.37) % 3.6) < 0.11 and expr not in ("laugh", "shock", "gasp")
    if talking and arms == "down" and who not in ("bondo2",): arms = "talk"
    lean = 0.0 if talking else math.sin(tt * 1.7 + len(who)) * 0.04
    X, Y_ = W2S(cam, x, y); S = s * cam[2]
    draw_char(P(lay), who, X, Y_, S, expr, mouth, look, blink, arms, tt, held, lean, None)
    return X, Y_, S

_CIRC = {}
def people(lay, cam, sh, tt):
    st = STAGE[sh["stage"]]; k, lt = line_at(tt)
    for who in sh["who"]:
        x, y, s = st[who]; look = 0; arms = "down"; held = None; e = "neutral"
        if who == "tota":
            if k == "T1_tota": arms, held, e = "phone", "phone", "scared"
            elif k == "T6_tota": arms = "point" if lt > 5.4 else "talk"
            look = 1 if k in ("T6_tota", "T2_tota") else 0
        elif who == "nana": e = "flat" if k != "T6_tota" else "smug"; look = -1; arms = "hips"
        elif who == "aziza": arms, held, e = "phone", "phone", "scared"
        elif who == "bondo2":
            e = "neutral" if sh["stage"] != "lobby" else "sleepy"
        elif who == "shatta":
            if sh["stage"] == "lobby1": look = 1 if math.sin(tt * 5.5) > 0 else -1; e = "scared"
        elif who == "zalata":
            arms, held = "hold", "nbpen"; e = "flat"
            if sh["stage"] == "bedroom" and k == "Z1_zalata" and lt > 4.2: arms, held = "down", None     # closes the notebook
        X, Y_, S = person(lay, cam, who, x, y, s, tt, e, look, arms, held)
        if who == "bondo2": _CIRC["cast"] = cast(lay, cam, x, y, s)
        if who == "aziza":                                                          # empty, opened envelope in the left hand
            Sx = S * CH["aziza"]["scale"]; sh_ = Y_ - 134 * Sx
            envelope(lay, cam, X - 40 * Sx, sh_ + 70 * Sx, Sx * 0.9)
        if who == "shatta" and sh["stage"] == "lobby1":
            p = P(lay); bx, by = W2S(cam, x + 95, y - 22); ball(p, bx, by, 22 * cam[2] * s / 1.62)

def mailboxes_note(img, cam, tt): pass

def lzt(img, x, y, s, size, fill, outer=(30, 10, 6), alpha=255):
    if size < 4: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = ImageFont.truetype(LZ, size)
    d.text((x, y), s, font=f, fill=outer + (alpha,), stroke_width=max(3, size // 9), stroke_fill=outer + (alpha,), anchor="mm", direction="rtl", language="ar")
    d.text((x, y), s, font=f, fill=fill + (alpha,), anchor="mm", direction="rtl", language="ar"); img.paste(lay, (0, 0), lay)
def popk(tt, t0, d=0.22):
    u = kk(tt, t0, t0 + d); return 0 if u <= 0 else (1 + 0.25 * math.sin(u * math.pi)) if u < 1 else 1

def sub(img, tt):
    k, lt = line_at(tt)
    if not k: return
    ch = CHUNK[k]; n = len(ch); dur = DUR[k]
    i = min(n - 1, int(lt / max(0.01, dur) * n))
    nm, col = NAME[WHO[k]]
    d = ImageDraw.Draw(img, "RGBA"); fn = ImageFont.truetype(LZ, 44)
    w = d.textlength(nm, font=fn, direction="rtl", language="ar")
    d.rounded_rectangle([540 - w / 2 - 22, 1395, 540 + w / 2 + 22, 1455], 18, fill=col + (235,))
    d.text((540, 1425), nm, font=fn, fill=(20, 12, 8), anchor="mm", direction="rtl", language="ar")
    txt = ch[i]; size = 70
    while ImageDraw.Draw(img).textlength(txt, font=ImageFont.truetype(LZ, size), direction="rtl", language="ar") > 960 and size > 40: size -= 4
    lzt(img, 540, 1520, txt, size, (255, 255, 255))

def vcam(sh, tt):
    c0, c1 = sh["c0"], sh["c1"]; k = ease((tt - sh["start"]) / max(0.01, sh["end"] - sh["start"]), sh.get("ease"))
    cx, cy, z = [a + (b - a) * k for a, b in zip(c0, c1)]; z = max(z, 1920 / 1080)
    cw, ch = VW / z, VH / z
    x0 = min(max(cx - cw / 2 + math.sin(tt * 0.9) * 3, 0), 1920 - cw); y0 = min(max(cy - ch / 2 + math.sin(tt * 1.3) * 2, 0), 1080 - ch)
    return x0, y0, z

def scene(sh, tt, cam):
    x0, y0, z = cam
    img = BG[sh["set"]].resize((int(VW * SS), int(VH * SS)), Image.BICUBIC, box=(x0, y0, x0 + VW / z, y0 + VH / z))
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    people(lay, cam, sh, tt)
    lay = tint_layer(lay, (255, 244, 230) if sh["set"] != "bedroom" else (215, 220, 255), 0.9)
    img.paste(lay, (0, 0), lay)
    return img.resize((VW, VH), Image.LANCZOS)

VIGV = VIG.resize((VW, VH))
HOOK = "مين سرق فلوس خالتي عزيزة؟"
TAGS = (("1 البواب", 2.88, 760), ("2 شطة", 3.96, 1020), ("3 زلطة", 4.92, 1290))
_F = {}
def frame(tt):
    sh = shot_at(tt)
    if sh["set"] == "end":
        if "f" not in _F: _F["f"] = scene(shots[-2], CARD - 0.05, vcam(shots[-2], CARD - 0.05))
        k = kk(tt, CARD, CARD + 0.4)
        fr = ImageEnhance.Brightness(_F["f"]).enhance(1 - 0.6 * k).filter(ImageFilter.GaussianBlur(7 * k))
        lzt(fr, 540, 520, "مين الحرامي؟", int(130 * popk(tt, CARD + 0.1, 0.3)) or 1, (255, 214, 90))
        for i, nm in enumerate(("1 - البواب", "2 - شطة", "3 - زلطة")):
            sc = popk(tt, CARD + 0.35 + i * 0.25, 0.25)
            if sc > 0: lzt(fr, 540, 800 + i * 190, nm, int(110 * sc), (255, 255, 255))
        sc = popk(tt, CARD + 1.3, 0.25)
        if sc > 0: lzt(fr, 540, 1430, "اكتب رقمه في الكومنتات", int(70 * sc), (255, 120, 90))
        return ImageChops.multiply(fr, VIGV)
    cam = vcam(sh, tt)
    fr = scene(sh, tt, cam)
    if sh["stage"] == "bandaq" and "bondo2" in sh["who"] and tt < T0E and tt > 2.9 and "cast" in _CIRC:   # red circle on the cast
        cx, cy, r = _CIRC["cast"]
        u = kk(tt, 2.9, 3.4); d = ImageDraw.Draw(fr)
        d.arc([cx - r * 1.3, cy - r * 1.3, cx + r * 1.3, cy + r * 1.3], -90, -90 + 360 * u, fill=(230, 30, 40), width=12)
    if sh["stage"] == "lobby" and T2S <= tt < T2S + DUR["T2_tota"] + 0.4:                                 # suspect tags
        for nm, w0, wx in TAGS:
            sc = popk(tt, T2S + w0, 0.25)
            if sc > 0:
                X, Y_ = W2S(cam, wx, FY - 440); lzt(fr, X, Y_, nm, int(62 * sc), (255, 230, 120))
    fr = ImageChops.multiply(fr, VIGV)
    if tt < 3.0:
        a_ = int(255 * min(1, (3.0 - tt) / 0.3)); d = ImageDraw.Draw(fr, "RGBA")
        d.rounded_rectangle([60, 220, 1020, 400], 40, fill=(20, 12, 8, int(a_ * 0.75)))
        lzt(fr, 540, 310, HOOK, int(74 * popk(tt, 0.0, 0.25)) or 74, (255, 214, 90), alpha=a_)
    if tt < T0E:
        lzt(fr, 540, 470 if tt < 3.0 else 290, "حل القضية اللي فاتت", 54, (255, 255, 255))
    lzt(fr, 540, 120, "مين الكداب؟", 58, (255, 214, 90))
    sub(fr, tt)
    return fr

def tone(f, dur, amp, decay=3.0):
    d_ = np.arange(int(SR * dur)) / SR; return (np.sin(2 * np.pi * f * d_) * np.exp(-d_ * decay) * amp).astype(np.float32)
def build_audio(path="mix.wav"):
    n = int(TOTAL * SR) + SR * 2; buf = np.zeros(n, dtype=np.float32); r = np.random.default_rng(21)
    mix_into(buf, lowpass(r.normal(0, 1, n).astype(np.float32), 300) * 0.012, 0, 1.0)
    try:
        mus = load_audio("sfx/music_noir.mp3"); mus = np.tile(mus, int(np.ceil(n / len(mus))))[:n]
        env = np.full(n, 0.22, np.float32)
        for st, k in lines:
            i, j = int((st - 0.1) * SR), int((st + DUR[k] + 0.15) * SR); env[max(0, i):min(n, j)] = 0.09
        env = np.convolve(env, np.ones(2205) / 2205, mode="same").astype(np.float32); buf += mus * env
    except Exception as e: print("no music", e)
    for s_ in shots[1:]: mix_into(buf, SFXF["whoosh"] * 0.22, s_["start"] - 0.12, 1.0)
    ring = np.concatenate([tone(880, 0.35, 0.10, 1) + tone(1320, 0.35, 0.06, 1), np.zeros(int(SR * 0.15), np.float32)] * 2)
    mix_into(buf, ring, T("T1_tota") - 0.9, 1.0)                                                # phone ring before the call
    mix_into(buf, SFXF["gasp"] * 0.35, T("A1_aziza") + 5.3, 1.0)
    mix_into(buf, tone(196, 0.6, 0.16, 3) + tone(185, 0.6, 0.13, 3), 2.95, 1.0)                  # sting on the cast
    for w0 in (2.88, 3.96, 4.92): mix_into(buf, tone(330, 0.25, 0.10, 8), T2S + w0, 1.0)          # suspect tags
    for k_, f in enumerate((784, 988, 1175, 1568)): mix_into(buf, tone(f, 0.4, 0.12, 6), CARD + 0.35 + k_ * 0.12, 1.0)
    for st, k in lines:
        v = AUD[k] / max(1e-6, np.percentile(np.abs(AUD[k]), 99.5)) * 0.8; mix_into(buf, v, st, 1.0)
    write_wav(buf[:int(TOTAL * SR)], path)

def render_v(out, stills=None, t0=0.0, t1=None):
    if stills:
        for tt in stills: frame(tt).save(f"still_{tt:.1f}.png")
        return
    t1 = TOTAL if t1 is None else t1
    pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(int(round(t0 * FPS)), int(round(t1 * FPS))):
        pr.stdin.write(frame(i / FPS).tobytes())
    pr.stdin.close(); pr.wait()

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 2))
    a = sys.argv[1:]
    if a[:1] == ["stills"]: render_v(None, [float(v) for v in a[1:]])
    elif a[:1] == ["times"]:
        for s_ in shots: print(s_["set"], s_.get("stage"), round(s_["start"], 2), round(s_["end"], 2))
        for st, k in lines: print(k, round(st, 2))
    elif a[:1] == ["part"]:
        i, n = int(a[1]), int(a[2]); s0 = round(TOTAL * i / n * FPS) / FPS; s1 = round(TOTAL * (i + 1) / n * FPS) / FPS
        render_v(f"v_{i}.mp4", None, s0, s1)
    elif a[:1] == ["audio"]: build_audio()
