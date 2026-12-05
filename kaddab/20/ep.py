# «مين الكداب؟» — عقد عزيزة (نسخة الفلاش) — produced 05/12 for Instinct (script: case3-script-flash.md, lines: voice-lines.md).
# Place: canonical «أوضة بندق وعزيزة» (daily/bg/bandaq_room.png), evening, birthday table + cake drawn in code.
# CLUE: Bandaq's RIGHT arm is in a white cast in EVERY shot (close-up in the hook before the flash); nobody mentions it.
# LIAR: ③ Bandaq — «مسكت الكرسي بإيدي اليمين». Vertical 1080x1920 only.
import sys; sys.path.insert(0, next(str(p / "s1e1") for p in __import__("pathlib").Path(__file__).resolve().parents if (p / "s1e1" / "paths.py").is_file())); from paths import ROOT, DELIVERY
exec(open(ROOT + "/trend/01/kit.py", encoding="utf-8").read())
from PIL import ImageFont, ImageChops
os.chdir(ROOT + "/kaddab/20")
LZ = ROOT + "/brand/fonts/Lalezar-Regular.ttf"
VW, VH = 1080, 1920
SFXF = {n: load_audio(f"sfx/{n}.mp3") for n in ("whoosh", "gasp")}
TXT = {"A1_aziza": "العقد!", "Z1_zalata": "واحد فيهم… بيكدب.", "A2_aziza": "كنت لابساه من لحظة… وبعد الفلاش… راح!",
       "Z2_zalata": "كل واحد يقول… كان بيعمل إيه.", "S1_shatta": "أنا كنت ماسك الموبايل بصوّر. إيديا الاتنين عليه.",
       "W1_sawsan": "أنا كنت بقطّع التورتة. السكينة في إيدي.", "B1_bawwab": "أنا مسكت الكرسي بإيدي اليمين… عشان عزيزة ما تقعش!",
       "Z3_zalata": "مين… الكداب؟", "Z4_zalata": "اكتب رقم الكداب!"}
KEYS = list(TXT)
WHO = {"A1_aziza": "aziza", "Z1_zalata": "zalata", "A2_aziza": "aziza", "Z2_zalata": "zalata", "S1_shatta": "shatta",
       "W1_sawsan": "sawsan", "B1_bawwab": "bondo2", "Z3_zalata": "zalata", "Z4_zalata": "zalata"}
NAME = {"aziza": ("عزيزة", (255, 120, 180)), "zalata": ("زلطة", (140, 220, 120)), "shatta": ("1 شطة", (255, 140, 80)),
        "sawsan": ("2 سوسن", (255, 190, 90)), "bondo2": ("3 بندق", (230, 170, 110))}
EXPR = {"A1_aziza": "shock", "Z1_zalata": "flat", "A2_aziza": "scared", "Z2_zalata": "neutral", "S1_shatta": "happy",
        "W1_sawsan": "neutral", "B1_bawwab": "smug", "Z3_zalata": "flat", "Z4_zalata": "happy"}
CHUNK = {k: [s.strip() for s in TXT[k].replace("…", "…|").replace(". ", ".|").split("|") if s.strip()] for k in KEYS}
load_lines(KEYS)
ROOM0 = _ld(ROOT + "/daily/bg/bandaq_room.png")
ROOM = ImageChops.multiply(ImageEnhance.Brightness(ROOM0).enhance(0.86), Image.new("RGB", (1920, 1080), (255, 236, 215)))   # evening, warm
def W2S(cam, x, y): x0, y0, z = cam; return (x - x0) * z, (y - y0) * z

# ---- staging (world 1920x1080) ----
FY = 975; S_ = 1.62
POS = {"zalata": (300, FY, S_), "shatta": (560, FY, S_), "aziza": (880, FY - 10, S_), "sawsan": (1110, FY - 10, S_ * 0.95),
       "bondo2": (1380, FY, S_)}
TABLE = (690, 1240, 945)                     # x0, x1, top y (in front of Aziza & Sawsan)
CAKE = (965, 945)

# ---------------- timeline ----------------
lines.clear(); shots.clear(); sfx.clear(); shakes.clear()
C_ = lambda cx, cy, z: (cx, cy, z)           # vertical camera: (centre x, centre y, zoom ≥ 1.777)
t = 0.0
shot("room", 0.0, 1.4, C_(560, 640, 1.9), C_(960, 640, 1.9))                       # moving: sweep across the guests
shot("room", 1.4, 2.9, C_(1340, 760, 2.4), C_(1350, 780, 3.6), ease="crash")      # CLOSE-UP: Bandaq's right-arm cast
shot("room", 2.9, 4.0, C_(960, 760, 2.6), C_(900, 760, 2.4))                      # back to the cake / candles, Shatta lifts the phone
FLASH = 3.8                                                                          # white for ~0.6 s
shot("room", 4.0, 4.6, C_(880, 620, 3.0), C_(880, 620, 3.1))                      # (white) → light returns on Aziza's empty neck
t = say(4.75, "A1_aziza") + 0.1
shot("room", 4.6, t, C_(880, 600, 3.2), C_(880, 600, 3.4), ease="crash")
s = t; t = say(t + 0.15, "Z1_zalata") + 0.2
shot("room", s, t, C_(320, 640, 2.8), C_(320, 640, 3.0))
s = t; t = say(t + 0.1, "A2_aziza") + 0.2
shot("room", s, t, C_(880, 640, 2.6), C_(880, 640, 2.8))
s = t; t = say(t + 0.1, "Z2_zalata") + 0.25
shot("room", s, t, C_(420, 640, 2.1), C_(400, 640, 2.3))
SUS = []
for k, who in (("S1_shatta", "shatta"), ("W1_sawsan", "sawsan"), ("B1_bawwab", "bondo2")):
    s = t; t = say(t + 0.15, k) + 0.35; SUS.append((s, t, who))
    x = POS[who][0]
    shot("room", s, t, C_(x, 660, 2.5), C_(x, 650, 2.75))
s = t; t = say(t + 0.2, "Z3_zalata") + 0.5
shot("room", s, t, C_(300, 600, 2.9), C_(300, 590, 3.5), ease="crash")
CARD = t
t = say(t + 0.6, "Z4_zalata") + 2.6
shot("end", CARD, t, None)
TOTAL = t

# ---------------- props ----------------
def table_cake(lay, cam, tt):
    p = P(lay); z = cam[2]
    x0, x1, ty = TABLE
    a = W2S(cam, x0, ty); b = W2S(cam, x1, ty + 36); p.rect(a[0], a[1], b[0], b[1], (240, 236, 228, 255), INK, 3 * z, 8 * z)   # cloth
    for i in range(7):                                                                                                     # cloth hem
        xx = x0 + 20 + i * (x1 - x0 - 40) / 6; c = W2S(cam, xx, ty + 50); p.ell(c[0], c[1], 18 * z, 14 * z, (240, 236, 228, 255), INK, 2 * z)
    for xx in (x0 + 40, x1 - 60):
        a = W2S(cam, xx, ty + 60); b = W2S(cam, xx + 22, 1080); p.rect(a[0], a[1], b[0], b[1], (110, 70, 40, 255), INK, 2 * z, 3 * z)
    cx, cy = CAKE
    a = W2S(cam, cx - 110, cy - 70); b = W2S(cam, cx + 110, cy); p.rect(a[0], a[1], b[0], b[1], (250, 200, 210, 255), INK, 3 * z, 14 * z)
    a = W2S(cam, cx - 110, cy - 76); b = W2S(cam, cx + 110, cy - 54); p.rect(a[0], a[1], b[0], b[1], (255, 250, 245, 255), INK, 2 * z, 12 * z)
    cut_ = tt >= SUS[1][0] if SUS else False
    for i in range(5):
        xx = cx - 80 + i * 40; base = W2S(cam, xx, cy - 76); top = W2S(cam, xx, cy - 112)
        p.rect(base[0] - 5 * z, top[1], base[0] + 5 * z, base[1], (90, 170, 255, 255), INK, 1.5 * z, 2 * z)
        lit = tt < FLASH + 0.3 or tt > FLASH + 0.9
        if lit:
            fl = math.sin(tt * 18 + i) * 3 * z
            p.ell(top[0], top[1] - 14 * z + fl, 7 * z, 12 * z, (255, 200, 60, 255), (255, 140, 30, 255), 1)

def cast(lay, cam, x, y, s):
    """white plaster cast + sling on Bandaq's RIGHT arm (screen-left arm), arms always 'down'."""
    z = cam[2]; S = s * z; X, Y_ = W2S(cam, x, y)
    sh = Y_ - 134 * S
    a = (X - 25 * S, sh + 22 * S); b = (X - 34 * S, sh + 74 * S)
    d = ImageDraw.Draw(lay)
    sx = SS
    for wdt, col in ((26, (25, 18, 12, 255)), (20, (248, 248, 244, 255))):
        d.line([(a[0] * sx, a[1] * sx), (b[0] * sx, b[1] * sx)], fill=col, width=int(wdt * S * sx))
        r = wdt * S * sx / 2
        for q in (a, b): d.ellipse([q[0] * sx - r, q[1] * sx - r, q[0] * sx + r, q[1] * sx + r], fill=col)
    for k_ in (0.35, 0.6, 0.85):                                                                         # plaster bands
        q = (a[0] + (b[0] - a[0]) * k_, a[1] + (b[1] - a[1]) * k_)
        d.line([((q[0] - 9 * S) * sx, q[1] * sx), ((q[0] + 9 * S) * sx, (q[1] - 2 * S) * sx)], fill=(200, 200, 195, 255), width=max(1, int(2 * S * sx)))
    d.line([((X - 20 * S) * sx, (sh + 4 * S) * sx), ((X + 18 * S) * sx, (sh + 70 * S) * sx)], fill=(70, 110, 170, 255), width=int(5 * S * sx))   # sling strap

def necklace(lay, cam, x, y, s, tt):
    if tt >= FLASH + 0.35: return
    z = cam[2]; S = s * z; X, Y_ = W2S(cam, x, y); sh = Y_ - 134 * S
    d = ImageDraw.Draw(lay); sx = SS
    for i in range(9):
        ang = math.pi * (0.15 + 0.7 * i / 8); px = X + math.cos(ang) * 24 * S; py = sh + 6 * S + math.sin(ang) * 14 * S
        r = 3.8 * S * sx; d.ellipse([px * sx - r, py * sx - r, px * sx + r, py * sx + r], fill=(255, 205, 50, 255), outline=(120, 80, 10, 255))
    px, py = X, sh + 22 * S; r = 6.5 * S * sx
    d.ellipse([px * sx - r, py * sx - r, px * sx + r, py * sx + r], fill=(220, 30, 60, 255), outline=(255, 215, 80, 255), width=max(1, int(1.5 * S * sx)))

def phone(lay, cam, x, y, s, tt):
    z = cam[2]; S = s * z; X, Y_ = W2S(cam, x, y); sh = Y_ - 134 * S
    up = tt >= 3.0 and tt < FLASH + 1.0 or (SUS and SUS[0][0] <= tt < SUS[0][1])
    hx, hy = (X + 46 * S, sh + 30 * S) if not up else (X + 60 * S, sh - 30 * S)
    d = ImageDraw.Draw(lay); sx = SS
    d.rounded_rectangle([(hx - 9 * S) * sx, (hy - 16 * S) * sx, (hx + 9 * S) * sx, (hy + 16 * S) * sx], int(3 * S * sx), fill=(30, 30, 40, 255), outline=(10, 10, 10, 255))
    return up

def knife(lay, cam, x, y, s):
    z = cam[2]; S = s * z; X, Y_ = W2S(cam, x, y); sh = Y_ - 134 * S
    hx, hy = X + 46 * S, sh + 30 * S; d = ImageDraw.Draw(lay); sx = SS
    d.line([(hx * sx, hy * sx), ((hx + 26 * S) * sx, (hy - 10 * S) * sx)], fill=(200, 205, 215, 255), width=int(4 * S * sx))
    d.line([((hx - 8 * S) * sx, (hy + 3 * S) * sx), (hx * sx, hy * sx)], fill=(60, 40, 20, 255), width=int(6 * S * sx))

def person(lay, cam, who, x, y, s, tt, expr, look=0, arms="down"):
    k, lt = line_at(tt); talking = k is not None and WHO.get(k) == who
    if talking: expr = EXPR[k]
    mouth = float(ENV[k][min(int(lt * FPS) + 2, len(ENV[k]) - 1)]) if talking else 0.0
    blink = ((tt + len(who) * 0.37) % 3.6) < 0.11 and expr not in ("laugh", "shock", "gasp")
    if talking and arms == "down" and who != "bondo2": arms = "talk"
    lean = 0.0 if talking else math.sin(tt * 1.7 + len(who)) * 0.04
    X, Y_ = W2S(cam, x, y); S = s * cam[2]
    draw_char(P(lay), who, X, Y_, S, expr, mouth, look, blink, arms, tt, None, lean, None)

def cast_people(lay, cam, tt):
    after = tt >= FLASH + 0.35
    for who in ("zalata", "shatta", "aziza", "sawsan", "bondo2"):
        x, y, s = POS[who]
        look = 0
        if who == "zalata": look = 1; e = "neutral" if not after else "flat"
        elif who == "aziza": e = "happy" if not after else "scared"
        elif who == "bondo2": e = "neutral" if not after else "shock"
        else: e = "happy" if not after else "shock"
        if STARE(tt) and who != "zalata": look = -1
        arms = "hold" if who in ("shatta", "sawsan") else "down"
        person(lay, cam, who, x, y, s, tt, e, look, arms)
        if who == "bondo2": cast(lay, cam, x, y, s)
        if who == "aziza": necklace(lay, cam, x, y, s, tt)
        if who == "shatta": phone(lay, cam, x, y, s, tt)
        if who == "sawsan": knife(lay, cam, x, y, s)
def STARE(tt): return SUS and tt >= SUS[-1][1]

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

def scene(tt, cam):
    x0, y0, z = cam
    img = ROOM.resize((int(VW * SS), int(VH * SS)), Image.BICUBIC, box=(x0, y0, x0 + VW / z, y0 + VH / z))
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    cast_people(lay, cam, tt)
    table_cake(lay, cam, tt)
    lay = tint_layer(lay, (255, 240, 222), 0.9)
    img.paste(lay, (0, 0), lay)
    return img.resize((VW, VH), Image.LANCZOS)

VIGV = VIG.resize((VW, VH))
HOOK = "عقد عزيزة اختفى في ثانية!"
_F = {}
def frame(tt):
    sh = shot_at(tt)
    if sh["set"] == "end":
        if "f" not in _F: _F["f"] = scene(CARD - 0.05, vcam(shots[-2], CARD - 0.05))
        k = kk(tt, CARD, CARD + 0.4)
        fr = ImageEnhance.Brightness(_F["f"]).enhance(1 - 0.6 * k).filter(ImageFilter.GaussianBlur(7 * k))
        lzt(fr, 540, 520, "مين الكداب؟", int(130 * popk(tt, CARD + 0.1, 0.3)) or 1, (255, 214, 90))
        for i, (n, nm) in enumerate((("1", "شطة"), ("2", "سوسن"), ("3", "بندق"))):
            tt0 = CARD + 0.35 + i * 0.25; sc = popk(tt, tt0, 0.25)
            if sc > 0: lzt(fr, 540, 800 + i * 190, f"{n} - {nm}", int(110 * sc), (255, 255, 255))
        if tt >= T("Z4_zalata"):
            lzt(fr, 540, 1430, "اكتب رقم الكداب في الكومنتات", int(66 * popk(tt, T("Z4_zalata"), 0.25)) or 1, (255, 120, 90))
        fr = ImageChops.multiply(fr, VIGV)
        return fr
    fr = scene(tt, vcam(sh, tt))
    if FLASH <= tt < FLASH + 0.75:                                                  # camera flash
        u = (tt - FLASH) / 0.75; a = 1.0 if u < 0.35 else max(0.0, 1 - (u - 0.35) / 0.65)
        fr = Image.blend(fr, Image.new("RGB", fr.size, (255, 255, 255)), a)
    fr = ImageChops.multiply(fr, VIGV)
    if tt < 3.0:
        a_ = int(255 * min(1, (3.0 - tt) / 0.3)); d = ImageDraw.Draw(fr, "RGBA")
        d.rounded_rectangle([90, 220, 990, 400], 40, fill=(20, 12, 8, int(a_ * 0.75)))
        lzt(fr, 540, 310, HOOK, int(80 * popk(tt, 0.0, 0.25)) or 80, (255, 214, 90), alpha=a_)
    lzt(fr, 540, 120, "مين الكداب؟", 58, (255, 214, 90))
    sub(fr, tt)
    return fr

def tone(f, dur, amp, decay=3.0):
    d_ = np.arange(int(SR * dur)) / SR; return (np.sin(2 * np.pi * f * d_) * np.exp(-d_ * decay) * amp).astype(np.float32)
def build_audio(path="mix.wav"):
    n = int(TOTAL * SR) + SR * 2; buf = np.zeros(n, dtype=np.float32); r = np.random.default_rng(20)
    mix_into(buf, lowpass(r.normal(0, 1, n).astype(np.float32), 300) * 0.012, 0, 1.0)
    try:
        mus = load_audio("sfx/music_noir.mp3"); mus = np.tile(mus, int(np.ceil(n / len(mus))))[:n]
        env = np.full(n, 0.22, np.float32)
        for st, k in lines:
            i, j = int((st - 0.1) * SR), int((st + DUR[k] + 0.15) * SR); env[max(0, i):min(n, j)] = 0.09
        env[int(FLASH * SR):int((FLASH + 0.9) * SR)] = 0.0
        env = np.convolve(env, np.ones(2205) / 2205, mode="same").astype(np.float32); buf += mus * env
    except Exception as e: print("no music", e)
    for s_ in shots[1:]: mix_into(buf, SFXF["whoosh"] * 0.22, s_["start"] - 0.12, 1.0)
    clk = r.normal(0, 1, int(SR * 0.04)).astype(np.float32) * np.exp(-np.arange(int(SR * 0.04)) / SR * 120) * 0.6   # shutter
    mix_into(buf, clk, FLASH - 0.02, 1.0); mix_into(buf, tone(2400, 0.25, 0.08, 14), FLASH, 1.0)
    mix_into(buf, SFXF["gasp"] * 0.4, FLASH + 0.75, 1.0)
    mix_into(buf, tone(196, 0.6, 0.18, 3) + tone(185, 0.6, 0.15, 3), 1.45, 1.0)                    # sting on the cast close-up
    for k_, f in enumerate((784, 988, 1175, 1568)): mix_into(buf, tone(f, 0.4, 0.12, 6), CARD + 0.35 + k_ * 0.12, 1.0)
    rms = lambda x: float(np.sqrt(np.mean(x ** 2))) + 1e-9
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
        for s_ in shots: print(s_["set"], round(s_["start"], 2), round(s_["end"], 2))
        for st, k in lines: print(k, round(st, 2))
    elif a[:1] == ["part"]:
        i, n = int(a[1]), int(a[2]); s0 = round(TOTAL * i / n * FPS) / FPS; s1 = round(TOTAL * (i + 1) / n * FPS) / FPS
        render_v(f"v_{i}.mp4", None, s0, s1)
    elif a[:1] == ["audio"]: build_audio()
