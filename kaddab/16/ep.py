# «مين الكداب؟» — القضية ١٦ «الجَوَابَات» (29/11). Script = kaddab/16/SCRIPT.md r4 (script dept v7 + Claude fixes); voices approved by Eslam 06:38
# («اعتمد»), one take each (audio/gens.txt; Z2 re-generated: «حاسبها» misread → «أنا كاتب كل حاجة في الكشكول»).
# Place: canonical lobby s1e10/bg/morning.png (day) — the real mailbox wall. Code-drawn: red line painted across the wall, one mailbox flap
# and the meter cover (same size, hinge, 4 screws, handle, line through both), chair.
# MECHANISM: all three say «إيدي ما بتوصلش للخط الأحمر». Shown before any statement: Sawsan (scale .92) stretches → fingertips stop under
# the line; Tota (.74) jumps twice → fetches the chair; in the BACKGROUND of Tota's shot the doorman (1.0) opens the meter cover ON the line
# (as if reading the meter) standing flat. ANSWER (producer only, opens case 17): ③ البواب.
# Reach is measured from the engine geometry, not guessed: arms "raise" puts the right hand at feet - 284*s*scale (engine.py A["raise"]).
import sys; sys.path.insert(0, next(str(p / "s1e1") for p in __import__("pathlib").Path(__file__).resolve().parents if (p / "s1e1" / "paths.py").is_file())); from paths import ROOT, DELIVERY
exec(open(ROOT + "/trend/01/kit.py", encoding="utf-8").read())
from PIL import ImageFont, ImageChops, ImageOps
import importlib.util
sys.path.insert(0, ROOT + "/s2"); import vnative as VN
os.chdir(ROOT + "/kaddab/16")
_sp = importlib.util.spec_from_file_location("props15", ROOT + "/kaddab/15/props.py"); PR = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(PR)
LZ = ROOT + "/brand/fonts/Lalezar-Regular.ttf"; DJ = ROOT + "/brand/fonts/DejaVuSans-Bold.ttf"
TXT = {"Z1": "إجابة القضية اللي فاتت… عزيزة كدبت! النهارده… الجوابات اختفت من صندوق العمارة.",
       "S1": "إيدي ما بتوصلش للخط الأحمر.",
       "T1": "وأنا كمان، إيدي ما بتوصلش للخط الأحمر.",
       "B1": "ولا أنا… إيدي ما بتوصلش للخط الأحمر. أنا صاحي أهو!",
       "Z2": "أنا كاتب كل حاجة في الكشكول… واحد فيهم بيكدب. اكتب رقم الكداب!"}
KEYS = list(TXT)
WHO = {"Z1": "zalata", "S1": "sawsan", "T1": "tota", "B1": "bondo2", "Z2": "zalata"}
NAME = {"zalata": ("زلطة", (140, 220, 120)), "tota": ("توتة", (255, 130, 190)), "sawsan": ("سوسن", (255, 170, 80)), "bondo2": ("البواب", (230, 170, 110))}
EXPR = {"Z1": "smug", "S1": "neutral", "T1": "happy", "B1": [(0, "sleepy"), (0.7, "happy")], "Z2": [(0, "smug"), (0.6, "neutral")]}
load_lines(KEYS)
CHV = {k: VN.chunk_times(TXT[k], ENV[k], FPS) for k in KEYS}
VN.set_font(LZ)

LOB = ImageEnhance.Brightness(_ld(ROOT + "/s1e10/bg/morning.png")).enhance(0.93)
STA = ImageChops.multiply(ImageEnhance.Brightness(_ld(ROOT + "/s1e1/bg/stairs_1080.png")).enhance(0.52), Image.new("RGB", (1920, 1080), (150, 170, 235)))
def W2S(cam, x, y): x0, y0, z = cam; return (x - x0) * z, (y - y0) * z

# ---------------- geometry (world = 1920x1080 lobby) ----------------
FEET = 1040; S0 = 2.61                                   # everyone at the wall stands at the same floor line, same base size
def reach(who, u=1.0): return FEET - (134 + 150 * u) * S0 * CH[who]["scale"]   # right-hand height with arms ("down"→"raise", u)
SAW_U = 0.8                                              # Sawsan's best stretch (arm blend) — her fingertips stay well under the line
LINE_Y = round(reach("bondo2") + 38)                      # the doorman's raised hand clears the line; Sawsan's stretch stops ~110 px under it
BOX = (300, LINE_Y); METER = (500, LINE_Y); CW, CHh = 58, 46  # mailbox flap + meter cover: identical size, centred on the line
def x_for(who, target_x): return target_x - 66 * S0 * CH[who]["scale"]            # stand so the raised right hand is under target_x
XS = {"sawsan": x_for("sawsan", BOX[0]), "tota": x_for("tota", BOX[0]) + 10, "bondo2": x_for("bondo2", METER[0])}
LPOS = {"sawsan": 230, "tota": 520, "bondo2": 820}          # statements + line-up: spaced in a row in front of the wall
XZ = 1180                                                  # Zalata (host) stands right, by the plant
print("LINE_Y", LINE_Y, "reach bondo2", round(reach("bondo2")), "sawsan", round(reach("sawsan", SAW_U)), "tota", round(reach("tota")), XS)

def cover(d, cx, cy, kind, open_=0.0, z=1.0, ox=0, oy=0):
    """kind 'box' (brass) or 'meter' (grey). Hinge on top; open_ lifts the cover (0..1)."""
    w, h = CW * z, CHh * z; x0, y0 = ox + (cx - CW / 2) * z, oy + (cy - CHh / 2) * z
    body = (122, 84, 40) if kind == "box" else (128, 134, 140); edge = (60, 38, 16) if kind == "box" else (60, 64, 70)
    d.rectangle([x0 - 4 * z, y0 - 4 * z, x0 + w + 4 * z, y0 + h + 4 * z], fill=edge)
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(18, 14, 12))                              # the opening (dark inside)
    if kind == "meter":                                                                    # meter dial inside
        d.ellipse([x0 + w * .25, y0 + h * .2, x0 + w * .75, y0 + h * .8], fill=(230, 230, 220)); d.line([(x0 + w / 2, y0 + h / 2), (x0 + w * .66, y0 + h * .35)], fill=(200, 30, 30), width=max(1, int(2 * z)))
    lift = h * (1 - 0.92 * open_)                                                          # cover rotates up on the top hinge
    if open_ < 1: d.rectangle([x0, y0 - (h - lift) * 0.0, x0 + w, y0 + lift], fill=body, outline=edge, width=max(1, int(2 * z)))
    if open_ > 0: d.rectangle([x0, y0 - h * 0.55 * open_, x0 + w, y0], fill=tuple(min(255, c + 25) for c in body), outline=edge, width=max(1, int(2 * z)))
    for sx, sy in ((0.12, 0.15), (0.88, 0.15), (0.12, 0.85), (0.88, 0.85)):                # 4 screws (frame)
        r = 2.6 * z; d.ellipse([x0 + w * sx - r - 4 * z * (1 if sx < .5 else -1) * 0, y0 + h * sy - r, x0 + w * sx + r, y0 + h * sy + r], fill=(40, 40, 40))
    d.rectangle([x0 + w * .42, y0 - 6 * z, x0 + w * .58, y0], fill=(70, 70, 70))           # hinge
    if open_ < 0.5: d.rectangle([x0 + w * .4, y0 + lift - 7 * z, x0 + w * .6, y0 + lift - 2 * z], fill=(40, 40, 40))   # small handle
def chair(d, x, y, z=1.0, ox=0, oy=0):
    X = lambda a: ox + (x + a) * z; Y = lambda b: oy + (y + b) * z
    wood = (140, 92, 48); dk = (84, 52, 24); s = S0
    d.rectangle([X(-60), Y(-190), X(60), Y(-176)], fill=wood, outline=dk)                   # seat
    for a in (-55, 50): d.rectangle([X(a), Y(-176), X(a + 10), Y(0)], fill=dk)                                     # legs
    d.rectangle([X(50), Y(-380), X(62), Y(-176)], fill=dk); d.rectangle([X(-55), Y(-380), X(-43), Y(-176)], fill=dk)  # back posts
    for b in (-370, -320, -270): d.rectangle([X(-55), Y(b), X(62), Y(b + 14)], fill=wood, outline=dk)

def wall_props(img, cam, tt, sh, Ssc):
    """draw line + covers in screen space on the supersampled image."""
    d = ImageDraw.Draw(img, "RGBA"); x0, y0, z = cam; z2 = z * Ssc; ox, oy = -x0 * z2, -y0 * z2
    d.line([(ox + 0 * z2, oy + LINE_Y * z2), (ox + 640 * z2, oy + LINE_Y * z2)], fill=(200, 28, 34, 235), width=max(2, int(9 * z2)))
    cover(d, *BOX, "box", box_open(tt), z2, ox, oy); cover(d, *METER, "meter", meter_open(tt), z2, ox, oy)

# ---------------- timeline ----------------
lines.clear(); shots.clear(); sfx.clear(); shakes.clear()
t = say(0.35, "Z1")
_ch = CHV["Z1"]; SPLIT = T("Z1") + next((off for off, w in _ch if "النهارده" in w), DUR["Z1"] * 0.45) - 0.12
shot("ans", 0.0, SPLIT, None, v=None)
WIDE = (SPLIT, t + 0.35)
shot("wall", WIDE[0], WIDE[1], (560, 560, 1.12), (520, 570, 1.22), v=((520, 560, 1.85), (XZ, 600, 1.9)), tin="whip", host=True)
t = WIDE[1]
INS = (t, t + 1.3); shot("wall", *INS, (400, LINE_Y + 10, 4.2), (400, LINE_Y + 10, 4.6), v=((400, LINE_Y + 10, 5.6), (400, LINE_Y + 10, 6.0)), tin="whip"); t = INS[1]
SAW = (t, t + 2.6); shot("wall", *SAW, (330, 520, 1.6), (330, 480, 1.7), v=((XS["sawsan"] + 80, 560, 1.95), (XS["sawsan"] + 90, 520, 2.05)), tin="whip"); t = SAW[1]
TOT = (t, t + 4.4); shot("wall", *TOT, (360, 560, 1.45), (380, 560, 1.5), v=((330, 600, 1.9), (360, 600, 1.95)), tin="whip"); t = TOT[1]
MET = (TOT[0] + 1.0, TOT[0] + 3.9)                                    # doorman opens the meter in the BACKGROUND of Tota's shot
JUMPS = (TOT[0] + 0.2, TOT[0] + 0.9); CH_IN = (TOT[0] + 2.4, TOT[0] + 3.6)
EMPTY = (t, t + 1.9); shot("wall", *EMPTY, (300, LINE_Y + 40, 3.0), (300, LINE_Y + 20, 3.4), v=((300, LINE_Y + 80, 4.0), (300, LINE_Y + 60, 4.4)), tin="whip"); t = EMPTY[1]
BOX_OPEN = (EMPTY[0] + 0.25, EMPTY[0] + 0.6)
def box_open(tt): return ease(kk(tt, *BOX_OPEN)) if tt < LINEUP0 else 0.0
def meter_open(tt):
    if MET[0] + 0.5 <= tt < MET[1] - 0.3: return ease(kk(tt, MET[0] + 0.5, MET[0] + 0.85)) * (1 - ease(kk(tt, MET[1] - 0.65, MET[1] - 0.3)))
    return 0.0
BADGES = t
def close(k, who):
    global t
    s = t; t = say(t + 0.15, k) + 0.25; x_ = LPOS[who]
    shot("wall", s, t, (x_ + 40, 640, 1.9), (x_ + 40, 640, 2.0), v=((x_ + 30, 640, 2.4), (x_ + 30, 640, 2.5)), tin="whip")
for k, who in (("S1", "sawsan"), ("T1", "tota"), ("B1", "bondo2")): close(k, who)
LINEUP0 = t; LINEUP = (t, t + 3.0)
shot("wall", *LINEUP, (520, 600, 1.45), (520, 600, 1.55), v=((230, 620, 2.2), (820, 620, 2.2)), lineup=True); t = LINEUP[1]
s_ = t; t = say(t + 0.15, "Z2") + 0.2
shot("wall", s_, t, (XZ + 30, 640, 1.9), (XZ + 30, 640, 2.05), v=((XZ + 20, 640, 2.4), (XZ + 20, 640, 2.55)), tin="whip", host=True)
Q = t; t = Q + 2.6; shot("q", Q, t, None, v=None, tin="flash")
TOTAL = t

def _shake(tt):
    sk = 0
    for st, amp in shakes:
        if 0 <= tt - st < 0.45: sk = max(sk, amp * (1 - (tt - st) / 0.45))
    return sk
def _cam(sh, tt, vert):
    c0, c1 = sh["v"] if vert else (sh["c0"], sh["c1"]); k = ease((tt - sh["start"]) / max(0.01, sh["end"] - sh["start"]))
    cx, cy, z = [a_ + (b_ - a_) * k for a_, b_ in zip(c0, c1)]
    if vert: z = max(z, 1920 / 1080); cw, ch = 1080 / z, 1920 / z
    else: cw, ch = 1920 / z, 1080 / z
    x0 = min(max(cx - cw / 2, 0), 1920 - cw); y0 = min(max(cy - ch / 2, 0), 1080 - ch); sk = _shake(tt)
    if sk: x0 = min(max(x0 + rng.normal(0, sk / z), 0), 1920 - cw)
    return x0, y0, z

# ---------------- who is where ----------------
def cast_at(sh, tt):
    """[(who, x, y, look, arms, held, walk, dim)]  all at S0"""
    C = []; lin = sh.get("lineup") or tt >= LINEUP0
    if (tt < SAW[0] and not lin) or sh.get("host"):
        C.append(("zalata", XZ, FEET, -1, "hold", "nbpen", None, 1.0))
    if SAW[0] <= tt < SAW[1]:                                                  # Sawsan stretches: fingertips stop under the line
        u = kk(tt, SAW[0] + 0.3, SAW[0] + 1.0) * (1 - kk(tt, SAW[1] - 0.5, SAW[1] - 0.1))
        C.append(("sawsan", XS["sawsan"], FEET, 1, ("down", "raise", u * SAW_U), None, None, 1.0))
    if TOT[0] <= tt < TOT[1]:
        if MET[0] <= tt < MET[1]:                                              # BACKGROUND: the doorman at the meter, flat-footed
            u = kk(tt, MET[0], MET[0] + 0.5) * (1 - kk(tt, MET[1] - 0.3, MET[1]))
            C.append(("bondo2", XS["bondo2"], FEET, 1, ("down", "raise", u), None, None, 0.82))
        elif tt < MET[0]: C.append(("bondo2", lerp(XS["bondo2"] + 420, XS["bondo2"], kk(tt, TOT[0], MET[0])), FEET, -1, "down", None, tt * 9, 0.82))
        else: C.append(("bondo2", lerp(XS["bondo2"], XS["bondo2"] + 420, kk(tt, MET[1], TOT[1])), FEET, 1, "down", None, tt * 9, 0.82))
        if tt < JUMPS[1] + 0.2:
            ph = kk(tt, *JUMPS) * 2; lift = abs(math.sin(ph * math.pi)) * 70 * (1 if tt < JUMPS[1] else 0)
            C.append(("tota", XS["tota"], FEET - lift, 1, ("down", "raise", min(1, kk(tt, JUMPS[0] - 0.1, JUMPS[0] + 0.1))), None, None, 1.0))
        elif tt < CH_IN[0]: C.append(("tota", lerp(XS["tota"], XS["tota"] + 640, kk(tt, JUMPS[1] + 0.2, CH_IN[0])), FEET, 1, "down", None, tt * 10, 1.0))
        else: C.append(("tota", lerp(XS["tota"] + 640, XS["tota"] + 150, kk(tt, *CH_IN)), FEET, -1, "hold", None, tt * 10 if tt < CH_IN[1] else None, 1.0))
    if lin or sh.get("speaker"):
        pass
    if tt >= BADGES and not sh.get("host"):                                     # statements + line-up: the three stand under the wall
        for who in ("sawsan", "tota", "bondo2"):
            C.append((who, LPOS[who], FEET, -1 if who == "bondo2" else 1, "down", None, None, 1.0))
    C.sort(key=lambda c: (c[7], c[2]))                                          # dimmed (background) first
    return C
def chair_x(tt):
    if TOT[0] <= tt < TOT[1]: return lerp(XS["tota"] + 700, XS["tota"] + 90, kk(tt, *CH_IN)) if tt >= CH_IN[0] else None
    if tt >= TOT[1]: return LPOS["tota"] + 120 if tt >= BADGES else XS["tota"] + 90
    return None

def draw_cast(lay, cam, sh, tt, Ssc):
    k, lt = line_at(tt)
    for who, x, y, look, arms, held, walk, dim in cast_at(sh, tt):
        talking = k is not None and WHO.get(k) == who
        e = expr_of(k, lt) if talking else ("neutral" if who == "bondo2" and MET[0] <= tt < MET[1] else "sleepy" if who == "bondo2" else "neutral" if tt < BADGES else ("smug" if who == "zalata" else "neutral"))
        mouth = float(ENV[k][min(int(lt * FPS) + 2, len(ENV[k]) - 1)]) if talking else 0.0
        a = "talk" if talking and arms == "down" else arms
        X, Y_ = W2S(cam, x, y); S = S0 * cam[2]
        L = Image.new("RGBA", lay.size, (0, 0, 0, 0)) if dim < 1 else lay
        draw_char(P(L), who, X, Y_, S, e, mouth, look, ((tt + len(who) * 0.37) % 3.6) < 0.11 and e != "sleepy", a, tt, held, 0.0, walk)
        if dim < 1:
            r_, g_, b_, a_ = L.split(); L = Image.merge("RGBA", (r_.point(lambda v: int(v * dim)), g_.point(lambda v: int(v * dim)), b_.point(lambda v: int(v * dim)), a_))
            lay.alpha_composite(L)

def scene(tt, sh, cam, size):
    Wd, Hd = size; x0, y0, z = cam
    img = LOB.resize((int(Wd * SS), int(Hd * SS)), Image.BICUBIC, box=(x0, y0, x0 + Wd / z, y0 + Hd / z))
    wall_props(img, cam, tt, sh, SS)
    cx = chair_x(tt)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    if cx is not None:
        q = W2S(cam, cx, FEET); dd = ImageDraw.Draw(lay)
        jig = (math.sin(tt * 40) * 6 if CH_IN[0] <= tt < CH_IN[1] else 0)
        chair(dd, (q[0] + jig) / (cam[2]) , q[1] / cam[2], cam[2] * SS * 1.0, 0, 0)
    draw_cast(lay, cam, sh, tt, SS)
    lay = tint_layer(lay, (255, 246, 232)); img.paste(lay, (0, 0), lay)
    return img.resize((Wd, Hd), Image.LANCZOS)

# ---------------- answer of case 15 (stairs shadow, same props as case 15) ----------------
def ans(tt, Wd, Hd):
    u = kk(tt, 0, SPLIT); x = lerp(1380, 1560, u); y = lerp(800, 660, u)
    L = PR.shadow_layer((1920, 1080), x, y, 1.15, tt, 232)
    img = PR.cast_shadow(STA.copy(), L, glow=(x + 180, y - 120, 560))
    if Wd > Hd: fr = img.resize((Wd, Hd), Image.LANCZOS); sx = Wd / 1920; offx = 0
    else:
        cw = 1080 * 9 / 16; offx = min(max(x - cw / 2 - 40, 0), 1920 - cw); fr = img.crop((int(offx), 0, int(offx + cw), 1080)).resize((Wd, Hd), Image.LANCZOS); sx = Hd / 1080
    fr = ImageChops.multiply(fr, VIG.resize(fr.size)); d = ImageDraw.Draw(fr, "RGBA")
    if tt > 0.9:                                                             # circle the knotted tarha + ladle in the shadow
        r = 150 * sx * popk(tt, 0.9); cx_, cy_ = (x - 90 - offx) * sx, (y - 230) * sx
        d.ellipse([cx_ - r, cy_ - r * 0.8, cx_ + r, cy_ + r * 0.8], outline=(255, 214, 60), width=10)
    vert = Hd > Wd; by = Hd * (0.07 if vert else 0.08); bh = 120 if vert else 100
    d.rectangle([0, by - bh / 2, Wd, by + bh / 2], fill=(30, 120, 60, 255)); lzt(fr, Wd / 2, by, "حل القضية ١٥: عزيزة", 78 if vert else 70, (255, 255, 255), (10, 40, 20))
    return fr

# ---------------- helpers (badges, card) ----------------
def lzt(img, x, y, s, size, fill, outer=(45, 12, 8), alpha=255, font=None, stroke=True):
    if size < 4: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = ImageFont.truetype(font or LZ, size)
    kw = dict(font=f, anchor="mm", direction="rtl", language="ar") if font is None else dict(font=f, anchor="mm")
    if stroke: d.text((x, y), s, fill=outer + (alpha,), stroke_width=max(3, size // 9), stroke_fill=outer + (alpha,), **kw)
    d.text((x, y), s, fill=fill + (alpha,), **kw)
    img.paste(lay, (0, 0), lay)
def popk(tt, t0, d=0.22):
    u = kk(tt, t0, t0 + d); return 0 if u <= 0 else (1 + 0.25 * math.sin(u * math.pi)) if u < 1 else 1
def badge(fr, x, y, n, sc, col):
    if sc <= 0: return
    d = ImageDraw.Draw(fr, "RGBA"); r = 44 * sc
    d.ellipse([x - r, y - r, x + r, y + r], fill=col + (255,), outline=(255, 255, 255, 255), width=max(1, int(6 * sc)))
    lzt(fr, x, y + 4 * sc, n, int(66 * sc), (255, 255, 255), font=DJ)
_src = open(ROOT + "/brand/pro.py", encoding="utf-8").read()
exec(_src[_src.index("CHILI = "):_src.index("def radial")])
os.chdir(ROOT + "/kaddab/16")
NUMS = (("sawsan", (150, 70, 190)), ("tota", (210, 60, 120)), ("bondo2", (170, 100, 40)))
def add_badges(fr, tt, sh, cam):
    if tt < BADGES or sh.get("host") or sh["set"] != "wall": return
    Wd, Hd = fr.size
    for i, (who, col) in enumerate(NUMS):
        x = LPOS[who]; S_ = S0 * CH[who]["scale"]; q = W2S(cam, x, FEET - 236 * S_ - 50 * S_)
        if -100 < q[0] < Wd + 100: badge(fr, q[0], max(q[1], 120 if Hd < Wd else 300), str(i + 1), min(1.15, cam[2] * 0.5) * popk(tt, BADGES + i * 0.12), col)
def q_card(tt, sh, Wd, Hd):
    vert = Hd > Wd; fr = Image.new("RGB", (Wd, Hd), (40, 12, 14)); d = ImageDraw.Draw(fr, "RGBA")
    for i in range(18):
        a0 = math.radians(i * 20 + tt * 6); b = a0 + math.radians(9); R = 3000
        d.polygon([(Wd / 2, Hd * 0.5), (Wd / 2 + R * math.cos(a0), Hd * 0.5 + R * math.sin(a0)), (Wd / 2 + R * math.cos(b), Hd * 0.5 + R * math.sin(b))], fill=(58, 18, 20))
    g = 1.25 if vert else 1.0; cy = Hd * 0.15
    d.rounded_rectangle([Wd / 2 - 210 * g, cy - 150 * g, Wd / 2 + 210 * g, cy - 70 * g], 30, fill=(200, 30, 40, 240))
    lzt(fr, Wd / 2, cy - 110 * g, "قضية ١٦", int(56 * g), (255, 255, 255), stroke=False)
    lzt(fr, Wd / 2, cy + 10 * g, "مين الكداب؟", int(120 * g * popk(tt, sh["start"] + 0.05, 0.3)), (255, 214, 90))
    lay = Image.new("RGBA", (int(Wd * SS), int(Hd * SS)), (0, 0, 0, 0)); p = P(lay)
    pos = [(Wd * 0.3, Hd * 0.5), (Wd * 0.7, Hd * 0.5), (Wd * 0.5, Hd * 0.8)] if vert else [(Wd * (0.25 + 0.25 * j), Hd * 0.78) for j in range(3)]
    sc = 1.4 if vert else 1.6
    for (who, col), (x, y) in zip(NUMS, pos):
        if popk(tt, sh["start"] + 0.2) > 0: draw_char(p, who, x, y, sc, "neutral", 0.0, 1, False, "down", tt, None, 0.0, None)
    L = lay.resize((Wd, Hd), Image.LANCZOS); fr.paste(L, (0, 0), L)
    for i, ((who, col), (x, y)) in enumerate(zip(NUMS, pos)):
        u = popk(tt, sh["start"] + 0.2 + i * 0.12); S_ = sc * CH[who]["scale"]
        badge(fr, x, y - 236 * S_ - 70 * S_, str(i + 1), 1.0 * g * u, col)
        lzt(fr, x, y + (46 if vert else 40), NAME[who][0], int(50 * g * u), (255, 255, 255))
    lzt(fr, Wd / 2, Hd * (0.93 if vert else 0.95), "اكتب رقم الكداب", int(66 * g * popk(tt, sh["start"] + 0.6)), (255, 255, 255))
    return fr
def tag(fr, Wd, Hd, tt):
    if tt < SPLIT or tt >= Q: return
    d = ImageDraw.Draw(fr, "RGBA"); vert = Hd > Wd; x, y = (Wd / 2, 110) if vert else (Wd - 150, 60)
    d.rounded_rectangle([x - 110, y - 32, x + 110, y + 32], 26, fill=(200, 30, 40, 220)); lzt(fr, x, y, "قضية ١٦", 42, (255, 255, 255), stroke=False)
def hook_text(fr, tt, Wd, Hd):
    if not (WIDE[0] + 0.4 <= tt < WIDE[1]): return
    vert = Hd > Wd; a_ = int(255 * min(1, (WIDE[1] - tt) / 0.3))
    lzt(fr, Wd / 2, Hd * (0.13 if vert else 0.12), "مين خد الجوابات؟", int((110 if vert else 96) * popk(tt, WIDE[0] + 0.4, 0.3)), (255, 214, 90), alpha=a_)

def frame(tt):
    sh = shot_at(tt)
    if sh["set"] == "ans": return finish(ans(tt, W, H), tt)
    if sh["set"] == "q": return finish(q_card(tt, sh, W, H), tt)
    cam = _cam(sh, tt, False); fr = scene(tt, sh, cam, (W, H)); add_badges(fr, tt, sh, cam)
    hook_text(fr, tt, W, H); tag(fr, W, H, tt)
    return finish(fr, tt)
def VWHO(k): return WHO.get(k) if k else None
def subtitle(img, tt):
    if shot_at(tt)["set"] != "q": k, lt = line_at(tt); VN.sub_v(img, k, lt, CHV, VWHO(k), cy=H - 80, size=60)
VN.NAMES.update({w: NAME[w] for w in NAME})
VIGV = VIG.resize((1080, 1920))
def vertical(_base, tt):
    sh = shot_at(tt); Wd, Hd = 1080, 1920
    if sh["set"] == "ans": fr = ans(tt, Wd, Hd)
    elif sh["set"] == "q": return q_card(tt, sh, Wd, Hd)
    else:
        cam = _cam(sh, tt, True); fr = scene(tt, sh, cam, (Wd, Hd)); add_badges(fr, tt, sh, cam); fr = ImageChops.multiply(fr, VIGV)
        if sh.get("tin") == "whip" and tt - sh["start"] < 0.16: fr = fr.filter(ImageFilter.BoxBlur(int(2 + 16 * (1 - (tt - sh["start"]) / 0.16))))
    hook_text(fr, tt, Wd, Hd); tag(fr, Wd, Hd, tt)
    k, lt = line_at(tt); VN.sub_v(fr, k, lt, CHV, VWHO(k), cy=1560, size=74)
    return fr

# ---------------- audio ----------------
def tone(f, dur, amp, decay=3.0):
    d_ = np.arange(int(SR * dur)) / SR; return (np.sin(2 * np.pi * f * d_) * np.exp(-d_ * decay) * amp).astype(np.float32)
def noise(dur, amp, seed=1): return (np.random.default_rng(seed).normal(0, 1, int(SR * dur)) * amp).astype(np.float32)
SFXF = {n: load_audio(ROOT + f"/trend/01/sfx/{n}.mp3") for n in ("whoosh", "stinger", "gasp")}
def build_audio(path="mix.wav"):
    n = int(TOTAL * SR) + SR * 3; buf = np.zeros(n, dtype=np.float32)
    dr = np.arange(int(Q * SR)) / SR                                            # mystery bed under the whole case (never silent)
    mix_into(buf, ((np.sin(2 * np.pi * 55 * dr) * 0.03 + np.sin(2 * np.pi * 82.5 * dr) * 0.016) * (1 + 0.3 * np.sin(2 * np.pi * 0.5 * dr))).astype(np.float32), 0.0, 1.0)
    for j in range(int(Q / 0.6)): mix_into(buf, tone(220 if j % 4 else 330, 0.12, 0.035, 18), 0.1 + j * 0.6, 1.0)   # ticking pulse
    for k_, f in enumerate((523, 659, 784)): mix_into(buf, tone(f, 0.4, 0.12, 7), 0.05 + k_ * 0.08, 1.0)             # answer chime
    mix_into(buf, SFXF["stinger"] * 0.26, SPLIT, 1.0)
    mix_into(buf, tone(900, 0.06, 0.12, 40), INS[0] + 0.3, 1.0)                                                          # metal tick on the insert
    for j in range(2): mix_into(buf, tone(180, 0.12, 0.25, 20), JUMPS[0] + 0.33 + j * 0.35, 1.0)                         # Tota lands ×2
    for j in range(int((CH_IN[1] - CH_IN[0]) / 0.09)): mix_into(buf, lowpass(noise(0.08, 0.06, 40 + j), 1800), CH_IN[0] + j * 0.09, 1.0)  # chair scrape
    mix_into(buf, tone(1200, 0.05, 0.08, 50), MET[0] + 0.5, 1.0); mix_into(buf, tone(1000, 0.05, 0.08, 50), MET[1] - 0.4, 1.0)  # meter flap (soft)
    mix_into(buf, tone(1100, 0.06, 0.14, 40), BOX_OPEN[0], 1.0); mix_into(buf, tone(90, 0.7, 0.2, 3), BOX_OPEN[1], 1.0)      # flap + DUN: empty
    for i in range(3): mix_into(buf, tone(660 + i * 165, 0.18, 0.14, 12), BADGES + i * 0.12, 1.0)
    mix_into(buf, SFXF["gasp"] * 0.0, 0, 1.0)
    laugh = ROOT + "/kaddab/07/audio/LAUGH.mp3"
    if os.path.exists(laugh): mix_into(buf, load_audio(laugh) * 0.25, T("B1") + DUR["B1"] + 0.05, 1.0)            # audience laugh SOUND (rule 9)
    for k_, f in enumerate((784, 988, 1175, 1568)): mix_into(buf, tone(f, 0.4, 0.13, 6), Q + k_ * 0.09, 1.0)
    for s_ in shots:
        if s_.get("tin") == "whip": mix_into(buf, SFXF["whoosh"] * 0.12, s_["start"] - 0.1, 1.0)
    for st_, k in lines:
        a = AUD[k]; v = a / max(1e-6, np.percentile(np.abs(a), 99.5)) * 0.8; mix_into(buf, v, st_, 1.0)
    write_wav(buf[:int(TOTAL * SR)], path)

def make_covers():
    def comp(Wd, Hd, vert):
        sh = dict(set="wall", start=LINEUP[0], end=LINEUP[1], c0=(520, 560, 1.4), c1=(520, 560, 1.4), v=((525, 560, 1.78), (525, 560, 1.78)), lineup=True)
        tt = LINEUP[0] + 1.0                                    # NO spoiler: the three under the line, not the doorman at the meter
        cam = _cam(sh, tt, vert); fr = scene(tt, sh, cam, (Wd, Hd)); d = ImageDraw.Draw(fr, "RGBA")
        if vert:
            d.rectangle([0, Hd * 0.70, Wd, Hd * 0.9], fill=(10, 6, 4, 190))
            lzt(fr, Wd / 2, Hd * 0.75, "مين خد", 160, (255, 255, 255)); lzt(fr, Wd / 2, Hd * 0.84, "الجوابات؟", 170, (255, 214, 60)); bx, by = Wd / 2, 140
        else:
            d.rectangle([0, Hd * 0.78, Wd, Hd * 0.97], fill=(10, 6, 4, 190)); lzt(fr, Wd * 0.5, Hd * 0.875, "مين خد الجوابات؟", 140, (255, 214, 60)); bx, by = 1620, 150
        d = ImageDraw.Draw(fr, "RGBA"); d.rounded_rectangle([bx - 200, by - 46, bx + 200, by + 46], 34, fill=(200, 30, 40, 240))
        lzt(fr, bx, by, "مين الكداب؟ • قضية ١٦", 42, (255, 255, 255), stroke=False)
        return fr
    os.makedirs(ROOT + "/publish/thumbs", exist_ok=True)
    comp(1080, 1920, True).save(ROOT + "/publish/thumbs/kaddab_e16_cover.jpg", quality=92)
    comp(1920, 1080, False).resize((1280, 720), Image.LANCZOS).save(ROOT + "/publish/thumbs/kaddab_e16_yt.jpg", quality=92)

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
