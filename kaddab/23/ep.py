# «مين الكداب؟» القضية 23 — «بسبوسة الجمعة» (from Krombo ep05 «طبق الفطار»: the kiosk is closed on Fridays). Islam 08/12 19:11.
# ZALATA narrates. Liar: ① رشدي — «اشتريت الجرنال من الكشك اللي ع الناصية», but it's Friday and the corner kiosk (الأهرام) is
# shuttered with a hand-written sign «أجازة يوم الجمعة» (seen in the suspects line-up BEFORE his line, and behind him while he lies).
# Places (fixed canon): wall (case-22 answer recap), Nana's living room (day), street (day), lobby, roof (day), stairs. Vertical only.
import sys; sys.path.insert(0, next(str(p / "s1e1") for p in __import__("pathlib").Path(__file__).resolve().parents if (p / "s1e1" / "paths.py").is_file())); from paths import ROOT, DELIVERY
exec(open(ROOT + "/trend/01/kit.py", encoding="utf-8").read())
from PIL import ImageFont, ImageChops
from locations import loc
os.chdir(ROOT + "/kaddab/23")
LZ = ROOT + "/brand/fonts/Lalezar-Regular.ttf"
VW, VH = 1080, 1920
SFXF = {n: load_audio(f"sfx/{n}.mp3") for n in ("whoosh", "gasp")}
TXT = {"Z0_zalata": "حل القضية اللي فاتت… البواب! قال إنه كان بيرش الشارع ساعتين… والشارع كان ناشف خالص!",
       "Z1_zalata": "صبح الجمعة… صينية البسبوسة بتاعة الحاجة نعناعة… كانت بتبرد ع الشباك… واختفت!",
       "N1_nana": "يا زلطة… البسبوسة اللي عاملاها للضيوف… طارت!",
       "Z2_zalata": "وأنا لما نزلت أدور… شكيت في التلاتة اللي كانوا صاحيين بدري.",
       "Z3_zalata": "عم رشدي كان داخل العمارة… لما سألته… قال:",
       "R1_roshdy": "أنا نزلت الساعة تمانية… اشتريت الجرنال من الكشك اللي ع الناصية… وطلعت على طول!",
       "Z4_zalata": "وتوتة كانت ع السطح… لما سألتها… قالت:",
       "T1_tota": "كنت بأكل القطط… وبلعب معاهم… هو ده ممنوع كمان؟!",
       "Z5_zalata": "وشطة… لقيته نازل ع السلم بالبيجامة… لما سألته… قال:",
       "S1_shatta": "أنا لسه صاحي حالًا… بص وشي!",
       "Z6_zalata": "أنا عرفت مين اللي خد البسبوسة… لو إنتو كمان عرفتوا… قولوا هو مين في الكومنتات!"}
KEYS = list(TXT)
WHO = {k: {"zalata": "zalata", "nana": "nana", "tota": "tota", "roshdy": "roshdy", "shatta": "shatta"}[k.split("_")[1]] for k in KEYS}
NAME = {"zalata": ("زلطة", (140, 220, 120)), "nana": ("الحاجة نعناعة", (120, 210, 170)), "roshdy": ("1 رشدي", (230, 190, 120)),
        "tota": ("2 توتة", (255, 150, 200)), "shatta": ("3 شطة", (255, 140, 80)), "bondo2": ("البواب", (230, 170, 110))}
EXPR = {"Z0_zalata": "smug", "Z1_zalata": "flat", "N1_nana": "scared", "Z2_zalata": "flat", "Z3_zalata": "neutral", "R1_roshdy": "smug",
        "Z4_zalata": "neutral", "T1_tota": "angry", "Z5_zalata": "neutral", "S1_shatta": "flat", "Z6_zalata": "smug"}
CHUNK = {k: [s.strip() for s in TXT[k].replace("…", "…|").replace("! ", "!|").replace("؟ ", "؟|").replace(". ", ".|").split("|") if s.strip()] for k in KEYS}
load_lines(KEYS)

def warm(img, lvl, tint): return ImageChops.multiply(ImageEnhance.Brightness(img).enhance(lvl), Image.new("RGB", img.size, tint))
BG = {"wall": warm(loc("wall"), 0.9, (175, 185, 240)),                          # case-22 recap: the dry pavement at night
      "living": warm(loc("living"), 2.5, (255, 246, 232)),                      # Friday morning
      "street": loc("street"),                                                  # Friday morning, shops shuttered
      "lobby": warm(loc("lobby"), 1.0, (255, 245, 230)),
      "roof": loc("roof"),
      "stairs": warm(loc("stairs"), 1.25, (255, 238, 215))}
def W2S(cam, x, y): x0, y0, z = cam; return (x - x0) * z, (y - y0) * z

S_ = 1.62; FY = 870; FW = 905; FST = 965
STAGE = {"wallB": {"bondo2": (1150, FW, S_)},
         "living1": {"nana": (1000, FY, S_)},
         "living2": {"zalata": (760, FY, S_), "nana": (980, FY, S_)},
         "street3": {"roshdy": (650, FY, S_), "tota": (835, FY, S_ * 1.05), "shatta": (1020, FY, S_)},
         "streetR": {"roshdy": (1140, FY, S_)},
         "lobbyR": {"roshdy": (980, FY, S_), "zalata": (760, FY, S_)},
         "roofT": {"tota": (900, FY, S_ * 1.05)},
         "stairsS": {"shatta": (1080, FST, S_)},
         "living3": {"zalata": (700, FY, S_), "nana": (980, FY, S_)}}
HOSE = (1330, FW)                     # case-22 clue: coiled, DRY hose on the pavement
TRAY = (820, 600)                     # Nana's empty basbousa tray on the living-room table
KIOSK = (1335, 460)                   # «الأهرام» shop shutter in street_day: sign hung here
CAT = (1080, FY)

# ---------------- timeline ----------------
lines.clear(); shots.clear(); sfx.clear(); shakes.clear()
C_ = lambda cx, z: (cx, 1080, z)
def SH(set_, s, e, c0, c1, stage, **kw): shot(set_, s, e, c0, c1, who=tuple(STAGE[stage]), stage=stage, **kw)
t = 0.15
s = 0.0; t = say(t, "Z0_zalata") + 0.25
SH("wall", s, t, C_(1230, 2.2), C_(1270, 2.6), "wallB")
S0E = t
s = t; t = say(t + 0.15, "Z1_zalata") + 0.2
SH("living", s, t, C_(950, 2.3), C_(860, 2.9), "living1", ease="smooth")
s = t; t = say(t + 0.2, "N1_nana") + 0.25
SH("living", s, t, C_(870, 2.4), C_(900, 2.7), "living2")
s = t; t = say(t + 0.15, "Z2_zalata") + 0.35
T2S = s
SH("street", s, t, C_(1340, 1.8), C_(835, 1.8), "street3", ease="smooth")
s = t; t = say(t + 0.1, "Z3_zalata") + 0.1
SH("lobby", s, t, C_(880, 2.3), C_(900, 2.6), "lobbyR")
s = t; t = say(t + 0.15, "R1_roshdy") + 0.35
SH("street", s, t, C_(1230, 2.3), C_(1240, 2.65), "streetR")
s = t; t = say(t + 0.1, "Z4_zalata") + 0.1
SH("roof", s, t, C_(960, 2.0), C_(940, 2.3), "roofT")
s = t; t = say(t + 0.15, "T1_tota") + 0.35
SH("roof", s, t, C_(950, 2.5), C_(950, 2.85), "roofT")
s = t; t = say(t + 0.1, "Z5_zalata") + 0.1
SH("stairs", s, t, C_(1100, 2.0), C_(1090, 2.3), "stairsS")
s = t; t = say(t + 0.15, "S1_shatta") + 0.45
SH("stairs", s, t, C_(1080, 2.6), C_(1080, 3.0), "stairsS")
s = t; t = say(t + 0.2, "Z6_zalata") + 0.4
SH("living", s, t, C_(840, 1.9), C_(820, 2.2), "living3", ease="smooth")
CARD = t
t = CARD + 4.2
shot("end", CARD, t, None)
TOTAL = t

# ---------------- props ----------------
def hose(lay, cam):
    p = P(lay); z = cam[2]; hx, hy = HOSE
    tap = W2S(cam, hx - 10, hy - 150)
    p.rect(tap[0] - 10 * z, tap[1] - 6 * z, tap[0] + 22 * z, tap[1] + 6 * z, (150, 150, 155, 255), INK, 2 * z, 3 * z)
    a = W2S(cam, hx - 6, hy - 144); b = W2S(cam, hx - 30, hy - 30)
    p.line([a, b], (40, 120, 60, 255), 6 * z)
    for i, (rx, ry) in enumerate(((70, 20), (56, 16), (42, 12), (28, 8))):
        c = W2S(cam, hx, hy - 10 - i * 3); p.ell(c[0], c[1], rx * z, ry * z, None, (40, 120, 60, 255), 6 * z)
    c = W2S(cam, hx + 60, hy - 30); p.rect(c[0] - 22 * z, c[1] - 34 * z, c[0] + 22 * z, c[1] + 6 * z, (90, 120, 170, 255), INK, 2 * z, 4 * z)

def tray(lay, cam):
    p = P(lay); z = cam[2]; X, Y_ = W2S(cam, *TRAY)
    p.ell(X, Y_, 70 * z, 16 * z, (200, 200, 205, 255), INK, 2.5 * z)                    # empty round tray, only crumbs left
    p.ell(X, Y_, 58 * z, 11 * z, (225, 225, 230, 255), None)
    for dx, dy in ((-20, -2), (6, 3), (24, -3), (-4, 4)):
        p.ell(X + dx * z, Y_ + dy * z, 3 * z, 2 * z, (210, 160, 70, 255), None)

def kiosk_sign(lay, cam):
    p = P(lay); z = cam[2]; X, Y_ = W2S(cam, *KIOSK)
    p.line([(X - 60 * z, Y_ - 70 * z), (X, Y_ - 110 * z)], INK, 2 * z); p.line([(X + 60 * z, Y_ - 70 * z), (X, Y_ - 110 * z)], INK, 2 * z)
    p.rect(X - 82 * z, Y_ - 70 * z, X + 82 * z, Y_ + 30 * z, (252, 248, 235, 255), INK, 2.5 * z, 3 * z)

def cat(lay, cam, tt):
    p = P(lay); z = cam[2]; X, Y_ = W2S(cam, *CAT); w = math.sin(tt * 5) * 6
    col = (235, 150, 60, 255)
    p.ell(X, Y_ - 26 * z, 34 * z, 20 * z, col, INK, 2.5 * z)
    hx, hy = X + 34 * z, Y_ - 46 * z; p.ell(hx, hy, 17 * z, 15 * z, col, INK, 2.5 * z)
    p.poly([(hx - 14 * z, hy - 8 * z), (hx - 9 * z, hy - 26 * z), (hx - 2 * z, hy - 12 * z)], col, INK, 2 * z)
    p.poly([(hx + 2 * z, hy - 12 * z), (hx + 9 * z, hy - 26 * z), (hx + 14 * z, hy - 8 * z)], col, INK, 2 * z)
    p.line([(X - 32 * z, Y_ - 30 * z), (X - 54 * z, Y_ - 56 * z + w * z)], col, 6 * z)
    p.ell(X - 30 * z, Y_ - 2 * z, 22 * z, 6 * z, (200, 200, 210, 255), INK, 2 * z)              # food dish

def paper(lay, cam, X, Y_, S):
    p = P(lay)
    x, y = X - 46 * S, Y_ - 92 * S
    p.rect(x - 16 * S, y - 22 * S, x + 16 * S, y + 22 * S, (238, 236, 226, 255), INK, 2 * S, 2 * S)
    for i in range(4): p.line([(x - 11 * S, y - 12 * S + i * 8 * S), (x + 11 * S, y - 12 * S + i * 8 * S)], (120, 120, 120, 255), 1.6 * S)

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

def people(lay, cam, sh, tt):
    st = STAGE[sh["stage"]]; k, lt = line_at(tt)
    if sh["set"] == "wall": hose(lay, cam)
    if sh["set"] == "living": tray(lay, cam)
    if sh["set"] == "street": kiosk_sign(lay, cam)
    if sh["set"] == "roof": cat(lay, cam, tt)
    for who in sh["who"]:
        x, y, s = st[who]; look = 0; arms = "down"; held = None; e = "neutral"
        if who == "nana":
            if sh["stage"] == "living1": e = "sad"
            elif k == "N1_nana": arms, e = "talk", "scared"
            else: e = "flat"; look = -1
        elif who == "tota":
            if sh["stage"] == "roofT": arms, e = ("hips", "angry") if k == "T1_tota" else ("down", "neutral")
            else: e = "flat"
        elif who == "roshdy":
            e = "smug" if sh["stage"] == "streetR" else "neutral"
        elif who == "shatta":
            e = "flat" if sh["stage"] == "stairsS" else "neutral"
        elif who == "bondo2":
            e = "shock"
        elif who == "zalata":
            arms = "point" if (k == "Z6_zalata" and lt > 3.6) else ("hips" if k != "Z6_zalata" else "talk"); e = "smug"
            if sh["stage"] == "living2": e = "neutral"; look = 1
        X, Y_, S = person(lay, cam, who, x, y, s, tt, e, look, arms, held)
        if who == "roshdy": paper(lay, cam, X, Y_, S)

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
HOOK = "مين خد بسبوسة الحاجة نعناعة؟"
TAGS = (("1 رشدي", 2.9, 650), ("2 توتة", 3.3, 835), ("3 شطة", 3.7, 1020))
_F = {}
def frame(tt):
    sh = shot_at(tt)
    if sh["set"] == "end":
        if "f" not in _F: _F["f"] = scene(shots[-2], CARD - 0.05, vcam(shots[-2], CARD - 0.05))
        k = kk(tt, CARD, CARD + 0.4)
        fr = ImageEnhance.Brightness(_F["f"]).enhance(1 - 0.6 * k).filter(ImageFilter.GaussianBlur(7 * k))
        lzt(fr, 540, 520, "مين الحرامي؟", int(130 * popk(tt, CARD + 0.1, 0.3)) or 1, (255, 214, 90))
        for i, nm in enumerate(("1 - رشدي", "2 - توتة", "3 - شطة")):
            sc = popk(tt, CARD + 0.35 + i * 0.25, 0.25)
            if sc > 0: lzt(fr, 540, 800 + i * 190, nm, int(110 * sc), (255, 255, 255))
        sc = popk(tt, CARD + 1.3, 0.25)
        if sc > 0: lzt(fr, 540, 1430, "اكتب رقمه في الكومنتات", int(70 * sc), (255, 120, 90))
        return ImageChops.multiply(fr, VIGV)
    cam = vcam(sh, tt)
    fr = scene(sh, tt, cam)
    if sh["stage"] == "wallB" and tt < S0E and tt > 3.4:                                                # recap: circle the dry hose
        u = kk(tt, 3.4, 4.0); X, Y_ = W2S(cam, HOSE[0] + 20, HOSE[1] - 40); z = cam[2]; d = ImageDraw.Draw(fr, "RGBA")
        d.arc([X - 120 * z, Y_ - 80 * z, X + 120 * z, Y_ + 70 * z], -90, -90 + 360 * u, fill=(230, 30, 40), width=12)
        if tt > 4.0: lzt(fr, X, Y_ - 120 * z, "ناشف!", int(70 * popk(tt, 4.0, 0.25)) or 1, (255, 230, 120))
    if sh["stage"] == "street3" and T2S <= tt < T2S + DUR["Z2_zalata"] + 0.4:                             # suspect tags
        for nm, w0, wx in TAGS:
            sc = popk(tt, T2S + w0, 0.25)
            if sc > 0:
                X, Y_ = W2S(cam, wx, FY - 440); lzt(fr, X, Y_, nm, int(62 * sc), (255, 230, 120))
    if sh["set"] == "street":
        X, Y_ = W2S(cam, KIOSK[0], KIOSK[1] - 32); z = cam[2]
        lzt(fr, X, Y_, "أجازة", int(30 * z), (200, 30, 30), outer=(252, 248, 235))
        lzt(fr, X, Y_ + 34 * z, "يوم الجمعة", int(26 * z), (200, 30, 30), outer=(252, 248, 235))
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
    n = int(TOTAL * SR) + SR * 2; buf = np.zeros(n, dtype=np.float32); r = np.random.default_rng(23)
    mix_into(buf, lowpass(r.normal(0, 1, n).astype(np.float32), 300) * 0.012, 0, 1.0)
    try:
        mus = load_audio("sfx/music_noir.mp3"); mus = np.tile(mus, int(np.ceil(n / len(mus))))[:n]
        env = np.full(n, 0.22, np.float32)
        for st, k in lines:
            i, j = int((st - 0.1) * SR), int((st + DUR[k] + 0.15) * SR); env[max(0, i):min(n, j)] = 0.09
        env = np.convolve(env, np.ones(2205) / 2205, mode="same").astype(np.float32); buf += mus * env
    except Exception as e: print("no music", e)
    for s_ in shots[1:]: mix_into(buf, SFXF["whoosh"] * 0.22, s_["start"] - 0.12, 1.0)
    mix_into(buf, SFXF["gasp"] * 0.35, T("Z1_zalata") + DUR["Z1_zalata"] - 0.8, 1.0)
    mix_into(buf, tone(196, 0.6, 0.16, 3) + tone(185, 0.6, 0.13, 3), 3.4, 1.0)                   # sting on the dry hose
    for w0 in (2.9, 3.3, 3.7): mix_into(buf, tone(330, 0.25, 0.10, 8), T2S + w0, 1.0)             # suspect tags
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
