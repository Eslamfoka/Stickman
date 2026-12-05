# «يوميات شطة وزلطة» — «العشا الرومانسي» (daily/25, 05/12, night run while the owner sleeps; idea 2 from Instinct, picked by Claude).
# Bandaq flips the main switch for a candle-light dinner: «الحب أغلى من الكهربا يا عزيزة.» → Aziza: «طب… واللحمة اللي في الفريزر…
# بتاعة العيد؟» → beat → Bandaq sprints back to the switch: «اللحمة!!» → lights on → audience laugh (sound only) → end card.
# Place: canonical «أوضة بندق وعزيزة» (daily/bg/bandaq_room.png). Vertical 1080x1920 only.
import sys; sys.path.insert(0, next(str(p / "s1e1") for p in __import__("pathlib").Path(__file__).resolve().parents if (p / "s1e1" / "paths.py").is_file())); from paths import ROOT, DELIVERY
exec(open(ROOT + "/trend/01/kit.py", encoding="utf-8").read())
from PIL import ImageFont, ImageChops
os.chdir(ROOT + "/daily/25")
LZ = ROOT + "/brand/fonts/Lalezar-Regular.ttf"
VW, VH = 1080, 1920
SFXF = {n: load_audio(f"sfx/{n}.mp3") for n in ("whoosh", "gasp")}
TXT = {"B1_bawwab": "النهارده يا عزيزة… عشا رومانسي… على نور الشمع!", "A1_aziza": "يا خبر! وقطعت الكهربا… عن الأوضة كلها؟",
       "B2_bawwab": "الحب… أغلى من الكهربا يا عزيزة.", "A2_aziza": "طب… واللحمة اللي في الفريزر… بتاعة العيد؟",
       "B3_bawwab": "اللحمة!!", "GROUP": ""}
KEYS = list(TXT)
WHO = {"B1_bawwab": "bondo2", "A1_aziza": "aziza", "B2_bawwab": "bondo2", "A2_aziza": "aziza", "B3_bawwab": "bondo2", "GROUP": "-"}
NAME = {"aziza": ("عزيزة", (255, 120, 180)), "bondo2": ("بندق", (230, 170, 110))}
EXPR = {"B1_bawwab": "happy", "A1_aziza": "shock", "B2_bawwab": "smug", "A2_aziza": "flat", "B3_bawwab": "shout", "GROUP": "laugh"}
CHUNK = {k: [s.strip() for s in TXT[k].replace("…", "…|").split("|") if s.strip()] for k in KEYS if TXT[k]}
load_lines(KEYS)
ROOM0 = _ld(ROOT + "/daily/bg/bandaq_room.png")
ROOM_LIT = ImageChops.multiply(ImageEnhance.Brightness(ROOM0).enhance(0.92), Image.new("RGB", (1920, 1080), (255, 240, 222)))
ROOM_DARK = ImageChops.multiply(ImageEnhance.Brightness(ROOM0).enhance(0.45), Image.new("RGB", (1920, 1080), (170, 165, 220)))
def W2S(cam, x, y): x0, y0, z = cam; return (x - x0) * z, (y - y0) * z

FY = 975; S_ = 1.65
SWITCH = (470, 560)
TABLE = (850, 1120, 940); CANDLES = [(940, 940), (1030, 940)]
AZ = (1260, FY - 10, S_)
BD_SW, BD_TB = (540, FY, S_), (790, FY, S_)

# ---------------- timeline ----------------
lines.clear(); shots.clear(); sfx.clear(); shakes.clear()
C_ = lambda cx, cy, z: (cx, cy, z)
t = say(0.1, "B1_bawwab")
FLIP1 = T("B1_bawwab") + 3.95                                                        # «…الشمع!» → click
shot("room", 0.0, FLIP1, C_(700, 640, 2.1), C_(600, 650, 2.4))
WALK1 = (FLIP1 + 0.3, FLIP1 + 1.5)                                                  # he walks over to the candles
s = FLIP1; t = say(FLIP1 + 0.45, "A1_aziza") + 0.15
shot("room", s, s + 0.9, C_(900, 640, 1.9), C_(920, 640, 1.95), tin="whip")      # dark wide: only candles
shot("room", s + 0.9, t, C_(AZ[0], 640, 2.7), C_(AZ[0], 640, 2.9), tin="whip")
s = t; t = say(t + 0.1, "B2_bawwab") + 0.3
shot("room", s, t, C_(BD_TB[0], 640, 2.7), C_(BD_TB[0], 640, 2.95), tin="whip")
BEAT1 = t; t += 0.7
shot("room", BEAT1, t, C_(1020, 650, 2.0), C_(1020, 650, 2.05))                    # two-shot, romantic music
s = t; t = say(t, "A2_aziza") + 0.15
shot("room", s, t, C_(AZ[0], 640, 2.8), C_(AZ[0], 640, 3.1), tin="whip")
FREEZE = t; t += 0.75
shot("room", FREEZE, t, C_(BD_TB[0], 600, 3.0), C_(BD_TB[0], 590, 3.6), ease="crash", tin="whip")   # his face drops
RUN = (t, t + 0.9); s = t; say(t + 0.05, "B3_bawwab")
FLIP2 = t + 0.95
shot("room", s, FLIP2 + 0.6, C_(760, 640, 1.85), C_(640, 640, 1.85), tin="whipl")
shakes.append((t + 0.1, 8))
LAUGH = FLIP2 + 0.15; say(LAUGH, "GROUP"); LU = min(DUR["GROUP"], 3.0)
shot("room", FLIP2 + 0.6, LAUGH + LU, C_(AZ[0], 640, 2.6), C_(AZ[0], 640, 2.7), tin="whip")      # Aziza, deadpan
END = LAUGH + LU
shot("end", END, END + 2.6, None); TOTAL = END + 2.6

def lights_on(tt): return tt < FLIP1 or tt >= FLIP2

# ---------------- drawing ----------------
def props(lay, cam, tt):
    p = P(lay); z = cam[2]
    a = W2S(cam, SWITCH[0] - 16, SWITCH[1] - 24); b = W2S(cam, SWITCH[0] + 16, SWITCH[1] + 24)
    p.rect(a[0], a[1], b[0], b[1], (235, 230, 215, 255), INK, 2 * z, 4 * z)
    up = lights_on(tt); c = W2S(cam, SWITCH[0], SWITCH[1] + (-9 if up else 9))
    p.rect(c[0] - 6 * z, c[1] - 9 * z, c[0] + 6 * z, c[1] + 9 * z, (180, 175, 160, 255), INK, 1.5 * z, 2 * z)
    x0, x1, ty = TABLE
    a = W2S(cam, x0, ty); b = W2S(cam, x1, ty + 30); p.rect(a[0], a[1], b[0], b[1], (196, 40, 60, 255), INK, 3 * z, 8 * z)
    for xx in (x0 + 30, x1 - 50):
        a = W2S(cam, xx, ty + 30); b = W2S(cam, xx + 20, 1080); p.rect(a[0], a[1], b[0], b[1], (110, 70, 40, 255), INK, 2 * z, 3 * z)
    a = W2S(cam, 975, ty - 14); p.ell(a[0], a[1], 40 * z, 12 * z, (250, 250, 250, 255), INK, 2 * z)                        # plates
    for cx, cy in CANDLES:
        base = W2S(cam, cx, cy); top = W2S(cam, cx, cy - 70)
        p.rect(base[0] - 7 * z, top[1], base[0] + 7 * z, base[1], (250, 245, 225, 255), INK, 1.5 * z, 2 * z)
        fl = math.sin(tt * 17 + cx) * 3 * z
        p.ell(top[0], top[1] - 14 * z + fl, 8 * z, 14 * z, (255, 200, 60, 255), (255, 140, 30, 255), 1)

def person(lay, cam, who, x, y, s, tt, expr, look=0, arms="down", walk=None):
    k, lt = line_at(tt); talking = k is not None and WHO.get(k) == who
    if talking: expr = EXPR[k]
    mouth = float(ENV[k][min(int(lt * FPS) + 2, len(ENV[k]) - 1)]) if talking else 0.0
    blink = ((tt + len(who) * 0.37) % 3.6) < 0.11 and expr not in ("laugh", "shock", "shout")
    if talking and arms == "down" and walk is None: arms = "talk"
    lean = 0.0 if (talking or walk is not None) else math.sin(tt * 1.7 + len(who)) * 0.04
    X, Y_ = W2S(cam, x, y); S = s * cam[2]
    draw_char(P(lay), who, X, Y_, S, expr, mouth, look, blink, arms, tt, None, lean, walk)

def bondo_state(tt):
    if tt < WALK1[0]:
        arms = "point" if tt > FLIP1 - 0.35 else "down"
        return BD_SW[0], -1 if tt > FLIP1 - 0.5 else 1, arms, None, "happy"
    if tt < WALK1[1]:
        u = ease(kk(tt, *WALK1)); return lerp(BD_SW[0], BD_TB[0], u), 1, "down", tt * 9, "happy"
    if tt < RUN[0]:
        e = "smug" if tt < FREEZE else "shock"
        return BD_TB[0], 1, "down", None, e
    if tt < RUN[1]:
        u = ease(kk(tt, *RUN)); return lerp(BD_TB[0], BD_SW[0], u), -1, "scared", tt * 16, "shout"
    return BD_SW[0], -1, "point" if tt < FLIP2 + 0.4 else "down", None, "shock"

def scene(tt, cam):
    x0, y0, z = cam
    src = ROOM_LIT if lights_on(tt) else ROOM_DARK
    img = src.resize((int(VW * SS), int(VH * SS)), Image.BICUBIC, box=(x0, y0, x0 + VW / z, y0 + VH / z))
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    bx, blook, barms, bwalk, bexpr = bondo_state(tt)
    ae = "neutral" if tt < FLIP1 else ("shock" if tt < BEAT1 else ("happy" if tt < T("A2_aziza") else "flat"))
    if tt >= FLIP2: ae = "flat"
    person(lay, cam, "aziza", AZ[0], AZ[1], AZ[2], tt, ae, -1)
    person(lay, cam, "bondo2", bx, FY, S_, tt, bexpr, blook, barms, bwalk)
    props(lay, cam, tt)
    if lights_on(tt): lay = tint_layer(lay, (255, 240, 222), 0.92)
    else:
        lay = tint_layer(lay, (200, 185, 215), 0.78)
    img.paste(lay, (0, 0), lay)
    fr = img.resize((VW, VH), Image.LANCZOS)
    if not lights_on(tt):                                                             # warm candle glow
        g = Image.new("L", (VW, VH), 0); d = ImageDraw.Draw(g)
        cx, cy = W2S(cam, 985, 880); r = 520 * z / 2.4 * (1 + 0.03 * math.sin(tt * 9))
        for i in range(12, 0, -1):
            rr = r * i / 12; d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=int(150 * (1 - i / 12) + 20))
        warm = Image.new("RGB", (VW, VH), (255, 170, 80))
        fr = Image.composite(ImageChops.screen(fr, warm), fr, g.point(lambda v: min(255, int(v * 1.1))))
    return fr

def lzt(img, x, y, s, size, fill, outer=(30, 10, 6), alpha=255):
    if size < 4: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = ImageFont.truetype(LZ, size)
    d.text((x, y), s, font=f, fill=outer + (alpha,), stroke_width=max(3, size // 9), stroke_fill=outer + (alpha,), anchor="mm", direction="rtl", language="ar")
    d.text((x, y), s, font=f, fill=fill + (alpha,), anchor="mm", direction="rtl", language="ar"); img.paste(lay, (0, 0), lay)
def popk(tt, t0, d=0.22):
    u = kk(tt, t0, t0 + d); return 0 if u <= 0 else (1 + 0.25 * math.sin(u * math.pi)) if u < 1 else 1

def sub(img, tt):
    k, lt = line_at(tt)
    if not k or k not in CHUNK: return
    ch = CHUNK[k]; n = len(ch); i = min(n - 1, int(lt / max(0.01, DUR[k]) * n))
    nm, col = NAME[WHO[k]]
    d = ImageDraw.Draw(img, "RGBA"); fn = ImageFont.truetype(LZ, 44)
    w = d.textlength(nm, font=fn, direction="rtl", language="ar")
    d.rounded_rectangle([540 - w / 2 - 22, 1395, 540 + w / 2 + 22, 1455], 18, fill=col + (235,))
    d.text((540, 1425), nm, font=fn, fill=(20, 12, 8), anchor="mm", direction="rtl", language="ar")
    txt = ch[i]; size = 72
    while ImageDraw.Draw(img).textlength(txt, font=ImageFont.truetype(LZ, size), direction="rtl", language="ar") > 960 and size > 40: size -= 4
    lzt(img, 540, 1520, txt, size, (255, 255, 255))

def vcam(sh, tt):
    c0, c1 = sh["c0"], sh["c1"]; k = ease((tt - sh["start"]) / max(0.01, sh["end"] - sh["start"]), sh.get("ease"))
    cx, cy, z = [a + (b - a) * k for a, b in zip(c0, c1)]; z = max(z, 1920 / 1080)
    shake = 0
    for st, amp in shakes:
        if 0 <= tt - st < 0.45: shake = max(shake, amp * (1 - (tt - st) / 0.45))
    cw, ch = VW / z, VH / z
    x0 = min(max(cx - cw / 2 + math.sin(tt * 0.9) * 3 + (rng.normal(0, shake / z) if shake else 0), 0), 1920 - cw)
    y0 = min(max(cy - ch / 2 + math.sin(tt * 1.3) * 2, 0), 1080 - ch)
    return x0, y0, z

VIGV = VIG.resize((VW, VH))
HOOK = "عشا رومانسي… على طريقة بندق!"
_F = {}
def frame(tt):
    sh = shot_at(tt)
    if sh["set"] == "end":
        if "f" not in _F: _F["f"] = scene(END - 0.05, vcam(shots[-2], END - 0.05))
        k = kk(tt, END, END + 0.4)
        fr = ImageEnhance.Brightness(_F["f"]).enhance(1 - 0.55 * k).filter(ImageFilter.GaussianBlur(7 * k))
        sc = popk(tt, END + 0.1, 0.3)
        if sc > 0:
            lzt(fr, 540, 640, "ابعتها لجوزك", int(120 * sc), (255, 214, 90))
            lzt(fr, 540, 780, "الرومانسي", int(110 * sc), (255, 255, 255))
        if tt >= END + 0.5:
            logo(fr, 540, 1100, 130); text(fr, 540, 1250, "@shattawzalata", 52, (255, 214, 90))
        return ImageChops.multiply(fr, VIGV)
    fr = ImageChops.multiply(scene(tt, vcam(sh, tt)), VIGV)
    if tt < 3.0:
        a_ = int(255 * min(1, (3.0 - tt) / 0.3)); d = ImageDraw.Draw(fr, "RGBA")
        d.rounded_rectangle([80, 220, 1000, 400], 40, fill=(20, 12, 8, int(a_ * 0.75)))
        lzt(fr, 540, 310, HOOK, int(76 * popk(tt, 0.0, 0.25)) or 76, (255, 214, 90), alpha=a_)
    sub(fr, tt)
    return fr

_src = open(ROOT + "/brand/pro.py", encoding="utf-8").read()
exec(_src[_src.index("CHILI = "):_src.index("def radial")])
os.chdir(ROOT + "/daily/25")

def tone(f, dur, amp, decay=3.0):
    d_ = np.arange(int(SR * dur)) / SR; return (np.sin(2 * np.pi * f * d_) * np.exp(-d_ * decay) * amp).astype(np.float32)
def build_audio(path="mix.wav"):
    n = int(TOTAL * SR) + SR * 2; buf = np.zeros(n, dtype=np.float32); r = np.random.default_rng(25)
    mix_into(buf, lowpass(r.normal(0, 1, n).astype(np.float32), 300) * 0.012, 0, 1.0)
    clk = r.normal(0, 1, int(SR * 0.03)).astype(np.float32) * np.exp(-np.arange(int(SR * 0.03)) / SR * 150) * 0.7
    for tc in (FLIP1, FLIP2): mix_into(buf, clk, tc, 1.0)
    # soft «romantic» pad in the dark (two sine chords), cut dead at FREEZE
    d0 = int(FLIP1 * SR); d1 = int(FREEZE * SR); tt_ = np.arange(d1 - d0) / SR
    pad = (np.sin(2 * np.pi * 261.6 * tt_) + np.sin(2 * np.pi * 329.6 * tt_) + np.sin(2 * np.pi * 392 * tt_)) * 0.025
    pad *= np.clip(tt_ / 0.6, 0, 1) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.5 * tt_)); buf[d0:d1] += pad.astype(np.float32)
    mix_into(buf, tone(880, 0.25, 0.12, 10), FREEZE, 1.0)                                    # record-scratch-ish ping
    for s_ in shots[1:]: mix_into(buf, SFXF["whoosh"] * 0.2, s_["start"] - 0.12, 1.0)
    for i in range(6): mix_into(buf, lowpass(r.normal(0, 1, int(SR * 0.05)).astype(np.float32), 1100) * np.exp(-np.arange(int(SR * 0.05)) / SR * 70) * 0.25, RUN[0] + i * 0.14, 1.0)
    rms = lambda x: float(np.sqrt(np.mean(x ** 2))) + 1e-9; ref = []
    for st, k in lines:
        if k == "GROUP": continue
        v = AUD[k] / max(1e-6, np.percentile(np.abs(AUD[k]), 99.5)) * 0.8; ref.append(rms(v)); mix_into(buf, v, st, 1.0)
    g = AUD["GROUP"][:int(SR * LU)].copy(); g[-int(SR * 0.4):] *= np.linspace(1, 0, int(SR * 0.4))
    mix_into(buf, g / rms(g) * float(np.mean(ref)) * 1.2, LAUGH, 1.0)
    for k_, f in enumerate((784, 988, 1175, 1568)): mix_into(buf, tone(f, 0.4, 0.12, 6), END + 0.1 + k_ * 0.09, 1.0)
    write_wav(buf[:int(TOTAL * SR)], path)

def render_v(out, stills=None, t0=0.0, t1=None):
    if stills:
        for tt in stills: frame(tt).save(f"still_{tt:.1f}.png")
        return
    t1 = TOTAL if t1 is None else t1
    pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(int(round(t0 * FPS)), int(round(t1 * FPS))): pr.stdin.write(frame(i / FPS).tobytes())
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
