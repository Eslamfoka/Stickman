# «مين الكداب؟» القضية 22 — «علبة دهب نعناعة» (from Krombo «الدكتور مراد»; Islam's structure 06/12 21:23: SHATTA narrates).
# Liar: ② البواب — «كنت برش الشارع قدام العمارة… من تسعة لحداشر», but the pavement in front of the building is bone-dry and the hose
# is coiled & dry against the wall (seen in the suspects line-up shot BEFORE his line, and behind him while he lies). Vertical only.
# Places (fixed canon): bandaq room, Nana's living room (night, lamps), the building's outside wall/pavement (s2e5 wall, night grade),
# the flat's bathroom, the lobby.
import sys; sys.path.insert(0, next(str(p / "s1e1") for p in __import__("pathlib").Path(__file__).resolve().parents if (p / "s1e1" / "paths.py").is_file())); from paths import ROOT, DELIVERY
exec(open(ROOT + "/trend/01/kit.py", encoding="utf-8").read())
from PIL import ImageFont, ImageChops
from locations import loc
os.chdir(ROOT + "/kaddab/22")
LZ = ROOT + "/brand/fonts/Lalezar-Regular.ttf"
VW, VH = 1080, 1920
SFXF = {n: load_audio(f"sfx/{n}.mp3") for n in ("whoosh", "gasp")}
TXT = {"S0_shatta": "حل القضية اللي فاتت… البواب! قال الألف جنيه… ومحدش قاله المبلغ!",
       "S1_shatta": "الحاجة نعناعة… علبة الدهب بتاعتها اتسرقت… وهي قاعدة في البيت… الساعة عشرة بالليل!",
       "N1_nana": "الحقني يا شطة! دهبي… وتحويشة السنين… اتسرقت!",
       "S2_shatta": "وأنا لما روحت… شكيت في التلاتة اللي كانوا صاحيين وقت السرقة.",
       "S3_shatta": "توتة كانت قاعدة مع الحاجة نعناعة بتتفرج ع التلفزيون… بس وقت السرقة… اختفت! لما سألتها… قالت:",
       "T1_tota": "كنت في الحمام… هو أنا ممنوع أدخل الحمام؟!",
       "S4_shatta": "وعم البواب كان صاحي… لما سألته… قال:",
       "B1_bawwab": "أنا من تسعة لحد حداشر… كنت برش الشارع قدام العمارة… ومسبتوش ولا دقيقة!",
       "S5_shatta": "وزلطة كان بيلعب كورة في الشارع… لما سألته… قال:",
       "Z1_zalata": "الكورة اتشاطت… ودخلت العمارة… جيت أجيبها بس… ليه؟ فيه حاجة؟",
       "S6_shatta": "أنا عرفت مين اللي سرق… لو إنتو كمان عرفتوا… قولوا هو مين في الكومنتات!"}
KEYS = list(TXT)
WHO = {k: {"shatta": "shatta", "nana": "nana", "tota": "tota", "bawwab": "bondo2", "zalata": "zalata"}[k.split("_")[1]] for k in KEYS}
NAME = {"shatta": ("شطة", (255, 140, 80)), "nana": ("الحاجة نعناعة", (120, 210, 170)), "tota": ("1 توتة", (255, 150, 200)),
        "bondo2": ("2 البواب", (230, 170, 110)), "zalata": ("3 زلطة", (140, 220, 120))}
EXPR = {"S0_shatta": "smug", "S1_shatta": "flat", "N1_nana": "scared", "S2_shatta": "flat", "S3_shatta": "neutral", "T1_tota": "angry",
        "S4_shatta": "neutral", "B1_bawwab": "smug", "S5_shatta": "neutral", "Z1_zalata": "flat", "S6_shatta": "smug"}
CHUNK = {k: [s.strip() for s in TXT[k].replace("…", "…|").replace("! ", "!|").replace("؟ ", "؟|").replace(". ", ".|").split("|") if s.strip()] for k in KEYS}
load_lines(KEYS)

def warm(img, lvl, tint): return ImageChops.multiply(ImageEnhance.Brightness(img).enhance(lvl), Image.new("RGB", img.size, tint))
BG = {"living": warm(loc("living"), 2.1, (255, 232, 205)),
      "bandaq": warm(_ld(ROOT + "/daily/bg/bandaq_room.png"), 0.95, (255, 242, 225)),
      "wall": warm(loc("wall"), 0.9, (175, 185, 240)),                        # outside wall + pavement, night
      "bath": warm(_ld(ROOT + "/daily/bg/bathroom.png"), 0.95, (255, 246, 235)),
      "lobby": warm(loc("lobby"), 0.8, (200, 205, 245))}                        # lobby at night
def W2S(cam, x, y): x0, y0, z = cam; return (x - x0) * z, (y - y0) * z

S_ = 1.62; FY = 870; FW = 905
STAGE = {"bandaq": {"bondo2": (900, FY, S_)},
         "living1": {"nana": (1000, FY, S_)},
         "living": {"tota": (760, FY, S_ * 1.05), "nana": (950, FY, S_)},
         "living3": {"shatta": (640, FY, S_), "tota": (840, FY, S_ * 1.05), "nana": (1030, FY, S_)},
         "wall3": {"tota": (620, FW, S_ * 1.05), "bondo2": (870, FW, S_), "zalata": (1120, FW, S_)},
         "wallB": {"bondo2": (1150, FW, S_)},
         "wallZ": {"zalata": (700, FW, S_)},
         "bath": {"tota": (1000, 900, S_ * 1.05)},
         "lobbyZ": {"zalata": (900, FY, S_)},
         "lobbyS": {"bondo2": (1000, FY, S_)}}
HOSE = (1330, FW)                     # coiled, DRY garden hose on the pavement against the wall
BOX = (800, 578)                      # Nana's opened, empty jewellery box on the living-room table

# ---------------- timeline ----------------
lines.clear(); shots.clear(); sfx.clear(); shakes.clear()
C_ = lambda cx, z: (cx, 1080, z)
def SH(set_, s, e, c0, c1, stage, **kw): shot(set_, s, e, c0, c1, who=tuple(STAGE[stage]), stage=stage, **kw)
t = 0.15
s = 0.0; t = say(t, "S0_shatta") + 0.25
SH("bandaq", s, t, C_(900, 2.0), C_(900, 2.3), "bandaq")
S0E = t
s = t; t = say(t + 0.15, "S1_shatta") + 0.2
SH("living", s, t, C_(950, 2.3), C_(860, 2.9), "living1", ease="smooth")
s = t
RING = t
t = say(t + 0.9, "N1_nana") + 0.25
SH("living", s, t, C_(1000, 2.6), C_(1000, 3.0), "living1")
s = t; t = say(t + 0.15, "S2_shatta") + 0.35
T2S = s
SH("wall", s, t, C_(640, 2.0), C_(1290, 2.0), "wall3", ease="smooth")
s = t; t = say(t + 0.1, "S3_shatta") + 0.1
SH("living", s, t, C_(860, 2.5), C_(850, 2.75), "living")
s = t; t = say(t + 0.15, "T1_tota") + 0.35
SH("bath", s, t, C_(1000, 2.4), C_(1000, 2.8), "bath")
s = t; t = say(t + 0.1, "S4_shatta") + 0.1
SH("lobby", s, t, C_(1000, 2.3), C_(1000, 2.6), "lobbyS")
s = t; t = say(t + 0.15, "B1_bawwab") + 0.35
SH("wall", s, t, C_(1240, 2.4), C_(1230, 2.75), "wallB")
s = t; t = say(t + 0.1, "S5_shatta") + 0.1
SH("wall", s, t, C_(700, 2.4), C_(720, 2.6), "wallZ")
s = t; t = say(t + 0.15, "Z1_zalata") + 0.35
SH("lobby", s, t, C_(900, 2.4), C_(900, 2.8), "lobbyZ")
s = t; t = say(t + 0.2, "S6_shatta") + 0.4
SH("living", s, t, C_(860, 1.9), C_(830, 2.2), "living3", ease="smooth")
CARD = t
t = CARD + 4.2
shot("end", CARD, t, None)
TOTAL = t

# ---------------- props ----------------
def hose(lay, cam):
    p = P(lay); z = cam[2]; hx, hy = HOSE
    tap = W2S(cam, hx - 10, hy - 150)
    p.rect(tap[0] - 10 * z, tap[1] - 6 * z, tap[0] + 22 * z, tap[1] + 6 * z, (150, 150, 155, 255), INK, 2 * z, 3 * z)      # wall tap
    a = W2S(cam, hx - 6, hy - 144); b = W2S(cam, hx - 30, hy - 30)
    p.line([a, b], (40, 120, 60, 255), 6 * z)
    for i, (rx, ry) in enumerate(((70, 20), (56, 16), (42, 12), (28, 8))):                                           # coil, dry
        c = W2S(cam, hx, hy - 10 - i * 3); p.ell(c[0], c[1], rx * z, ry * z, None, (40, 120, 60, 255), 6 * z)
    c = W2S(cam, hx + 60, hy - 30); p.rect(c[0] - 22 * z, c[1] - 34 * z, c[0] + 22 * z, c[1] + 6 * z, (90, 120, 170, 255), INK, 2 * z, 4 * z)   # empty bucket

def jbox(lay, cam, tt):
    p = P(lay); z = cam[2]; X, Y_ = W2S(cam, *BOX)
    p.rect(X - 46 * z, Y_ - 26 * z, X + 46 * z, Y_, (150, 30, 50, 255), INK, 2.5 * z, 4 * z)                          # open box, empty velvet
    p.rect(X - 40 * z, Y_ - 22 * z, X + 40 * z, Y_ - 6 * z, (90, 10, 30, 255), None)
    p.poly([(X - 46 * z, Y_ - 26 * z), (X + 46 * z, Y_ - 26 * z), (X + 40 * z, Y_ - 70 * z), (X - 40 * z, Y_ - 70 * z)], (170, 40, 60, 255), INK, 2.5 * z)
    p.ell(X, Y_ - 26 * z, 5 * z, 4 * z, (240, 200, 60, 255), INK, 1.5 * z)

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
    if sh["set"] == "wall": hose(lay, cam)
    if sh["set"] == "living": jbox(lay, cam, tt)
    for who in sh["who"]:
        x, y, s = st[who]; look = 0; arms = "down"; held = None; e = "neutral"
        if who == "nana":
            if k == "N1_nana" or (sh["stage"] == "living1" and RING - 0.1 < tt): arms, held, e = "phone", "phone", "scared"
            elif sh["stage"] == "living1": e = "sad"
            else: e = "flat"; look = -1
        elif who == "tota":
            if sh["stage"] == "bath": arms, e = "hips", "angry"
            elif sh["stage"] == "wall3": e = "flat"
            else: look = 1; e = "neutral"
        elif who == "bondo2":
            if sh["stage"] == "wallB": arms = "hips"
            elif sh["stage"] == "lobbyS": e = "neutral"
            elif sh["stage"] == "bandaq": e = "shock"
        elif who == "zalata":
            if sh["stage"] == "lobbyZ": look = 1 if math.sin(tt * 4.5) > 0 else -1; e = "flat"
        elif who == "shatta":
            arms = "point" if (k == "S6_shatta" and lt > 3.6) else ("hips" if k != "S6_shatta" else "talk"); e = "smug"
        X, Y_, S = person(lay, cam, who, x, y, s, tt, e, look, arms, held)
        if who == "zalata" and sh["stage"] in ("lobbyZ", "wallZ"):
            p = P(lay); bx, by = W2S(cam, x + 95, y - 22); ball(p, bx, by, 22 * cam[2] * s / 1.62)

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
HOOK = "مين سرق دهب الحاجة نعناعة؟"
TAGS = (("1 توتة", 2.1, 620), ("2 البواب", 2.5, 870), ("3 زلطة", 2.9, 1120))
_F = {}
def frame(tt):
    sh = shot_at(tt)
    if sh["set"] == "end":
        if "f" not in _F: _F["f"] = scene(shots[-2], CARD - 0.05, vcam(shots[-2], CARD - 0.05))
        k = kk(tt, CARD, CARD + 0.4)
        fr = ImageEnhance.Brightness(_F["f"]).enhance(1 - 0.6 * k).filter(ImageFilter.GaussianBlur(7 * k))
        lzt(fr, 540, 520, "مين الحرامي؟", int(130 * popk(tt, CARD + 0.1, 0.3)) or 1, (255, 214, 90))
        for i, nm in enumerate(("1 - توتة", "2 - البواب", "3 - زلطة")):
            sc = popk(tt, CARD + 0.35 + i * 0.25, 0.25)
            if sc > 0: lzt(fr, 540, 800 + i * 190, nm, int(110 * sc), (255, 255, 255))
        sc = popk(tt, CARD + 1.3, 0.25)
        if sc > 0: lzt(fr, 540, 1430, "اكتب رقمه في الكومنتات", int(70 * sc), (255, 120, 90))
        return ImageChops.multiply(fr, VIGV)
    cam = vcam(sh, tt)
    fr = scene(sh, tt, cam)
    if sh["stage"] == "bandaq" and tt < S0E and tt > 3.2:                                               # «الألف جنيه» bubble, circled
        u = kk(tt, 3.2, 3.5); d = ImageDraw.Draw(fr, "RGBA")
        d.rounded_rectangle([250, 330, 830, 450], 40, fill=(255, 255, 255, int(235 * u)), outline=(20, 12, 8, int(255 * u)), width=5)
        d.polygon([(470, 450), (540, 450), (520, 510)], fill=(255, 255, 255, int(235 * u)))
        lzt(fr, 540, 390, "بالألف جنيه دول؟", int(66 * popk(tt, 3.2, 0.25)) or 1, (30, 20, 10), outer=(255, 255, 255))
        if tt > 3.6:
            v = kk(tt, 3.6, 4.0); d.arc([215, 305, 865, 475], -90, -90 + 360 * v, fill=(230, 30, 40), width=12)
    if sh["stage"] == "wall3" and T2S <= tt < T2S + DUR["S2_shatta"] + 0.4:                             # suspect tags
        for nm, w0, wx in TAGS:
            sc = popk(tt, T2S + w0, 0.25)
            if sc > 0:
                X, Y_ = W2S(cam, wx, FW - 440); lzt(fr, X, Y_, nm, int(62 * sc), (255, 230, 120))
    fr = ImageChops.multiply(fr, VIGV)
    if tt < 3.0:
        a_ = int(255 * min(1, (3.0 - tt) / 0.3)); d = ImageDraw.Draw(fr, "RGBA")
        d.rounded_rectangle([60, 220, 1020, 400], 40, fill=(20, 12, 8, int(a_ * 0.75)))
        lzt(fr, 540, 310, HOOK, int(74 * popk(tt, 0.0, 0.25)) or 74, (255, 214, 90), alpha=a_)
    if tt < S0E:
        lzt(fr, 540, 470 if tt < 3.0 else 240, "حل القضية اللي فاتت", 54, (255, 255, 255))
    lzt(fr, 540, 120, "مين الكداب؟", 58, (255, 214, 90))
    sub(fr, tt)
    return fr

def tone(f, dur, amp, decay=3.0):
    d_ = np.arange(int(SR * dur)) / SR; return (np.sin(2 * np.pi * f * d_) * np.exp(-d_ * decay) * amp).astype(np.float32)
def build_audio(path="mix.wav"):
    n = int(TOTAL * SR) + SR * 2; buf = np.zeros(n, dtype=np.float32); r = np.random.default_rng(22)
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
    mix_into(buf, ring, RING, 1.0)                                                               # phone ring before Nana's call
    mix_into(buf, SFXF["gasp"] * 0.35, T("S1_shatta") + 3.0, 1.0)
    mix_into(buf, tone(196, 0.6, 0.16, 3) + tone(185, 0.6, 0.13, 3), 3.6, 1.0)                   # sting on «الألف جنيه»
    for w0 in (2.1, 2.5, 2.9): mix_into(buf, tone(330, 0.25, 0.10, 8), T2S + w0, 1.0)             # suspect tags
    for k_ in range(int(DUR["S1_shatta"] * 2)): mix_into(buf, tone(1800, 0.03, 0.05, 60), T("S1_shatta") + k_ * 0.5, 1.0)   # clock ticks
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
