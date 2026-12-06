# عمارة نعناعة — Brand bible & handoff for the next Claude session

You are continuing a long project with the same user (Egyptian; writes in Egyptian Arabic — always reply in Egyptian Arabic, short and friendly).
This file describes the **whole brand** (many seasons will follow), not one season.
Read in order: this file → `docs/directing.md` → `docs/locations.md` → `docs/brand.md` (world & characters canon) → `docs/production.md` (pipeline & rules) → `docs/status.md` (what's done / what's next) → `voices/دليل الأصوات - عمارة نعناعة.txt`.

## The idea in one paragraph
«عمارة نعناعة» is the user's own original cartoon brand: big-white-head stickman characters (style like «فشارة»), Egyptian dialect, for the whole family. Everything happens in one old popular Cairo building — «عمارة نعناعة» — and its residents. The brand is built as **seasons of short daily mystery serials**: each season has one big secret in the building, split into ~10 daily episodes (≈1.5–2.5 min each). Every episode = hook in the first 3 seconds → events → an audience puzzle («اكتبوا حلكم في الكومنتات») → a cliffhanger; the next episode opens with the puzzle answer. Tone: light family horror (darkness, whispers, shadows, knocks — never blood, never real ghosts; everything has a logical explanation at the end) always broken by comedy. Goal: go viral and monetize on YouTube, TikTok and Facebook (horizontal for YouTube, vertical cut for TikTok/Reels/Shorts, plus a full-season compilation "movie").

## Brand name = «شطة وزلطة» (channels/handles). «عمارة نعناعة» is ONE series inside it. The brand has 5 series (see `docs/series.md`, `docs/calendar.md`)
عمارة نعناعة (main mystery serial) + يوميات شطة وزلطة + لو...؟ + زلطة بيشرح + ترند الأسبوع — same trio (شطة، زلطة، توتة) everywhere. Goal: build a 1-month buffer before publishing daily.

## Who does what
Claude does everything: story, fully diacritized scripts, voices (ElevenLabs MCP connector), animation (Python/PIL engine in `engine/` → actually `s1e1/engine.py`), rendering (ffmpeg), editing and delivery. The user reviews pronunciation and gives notes.

## Non-negotiable working rules (from the user)
1. Pronunciation must be perfect. Run a **numbered pronunciation test** of risky words before generating any new dialogue; wait for the user's per-number OK. After generating, send one review MP3 of all lines in order. Fix any word he flags.
2. **One take per line** (`generations_count=1`).
3. Each episode must beat the previous one: faster rhythm, more events, more mystery/thrill, more professional animation, zero mistakes.
4. Design **brand-owned voices** (ElevenLabs Voice Design) for every recurring character — don't use other people's library voices for main characters (monetization).
5. Never accept passwords / tokens from the user.
7. **STANDING RULE (user, 2026-11-12) — never wait to be reminded:** once the user approves the voices of an episode, go straight to animation and apply the full `docs/directing.md` checklist ("Episode checklist") on your own: chained cause→effect events, motivated entrances (called / knocked / heard / on the way), exits with the BACK to camera, real TV camera coverage, real acting + listener reactions, and every episode must clearly beat the previous one in directing, thrill, suspense, picture quality, camera angles, correct pronunciation and comedy. The user should never have to repeat this.
8. **LOCATIONS ARE FIXED (user, 2026-11-12):** a place that already appeared (rooms, lobby, basement, studio, street, roof, Pasha's car…) must look exactly the same in every episode — only day/night/lighting may change. Use `docs/locations.md` + `s1e1/locations.py` (`loc(name, tod)`); never generate a new picture of an existing place; new places get added to that table once and reused.
9. **NO «ههههه» TEXT ON SCREEN (user, 2026-11-15):** the laugh after a punchline is audience-laugh SOUND only, never laughing text drawn on the picture — every video, every series.
10. **DAILY PLAN (user, 2026-11-20):** every day 3 videos — «مين الكداب؟» case at **20:00 Kuwait** + at **23:00 Kuwait** BOTH an «عمارة نعناعة» episode AND a comedy sketch. See `docs/calendar.md`.
11. **GROWTH RULES (user, 2026-11-21 «ثبت كله» + rules 27–32 on 2026-11-23):** all 26 rules in `docs/growth_rules.md` apply to EVERY new video (no static cover at the start, real 9:16 vertical, short synced subtitles, new covers/thumbnails/captions, share/follow CTAs). Read it before making any video.
12. **ACCOUNTABILITY LOOP (user, 2026-11-27):** before preparing or building any video, read `docs/accountability.md` and the plan files it lists, and record the read in `publish/metrics/daily-log.md`. Every day at 21:00 Kuwait: log account numbers, match daily target vs actual (the 1,000-per-platform monthly goal, amended 2026-11-27, lives in `docs/accountability.md`), and write the evidence-based reason for any miss. Plan tasks get done day by day; missed ones get caught up and logged.
13. **NO UNREQUESTED SCRIPTS (user, 2026-12-06):** never write new scripts/episodes/sketches the user (or a task he explicitly gave) did not ask for — not even as "drafts to choose from". Offer, don't write.
6. **Directing rules for the whole project** in `docs/directing.md`: motivated transitions (a sound/call/discovery triggers every next scene), motivated entrances (nobody pops in), real TV-series camera coverage (wide/OTS/CU/insert/POV, purposeful moves), zero dialogue mistakes, more thrill AND keep the comedy. Read it before writing any script.

## Repo layout
- `s1e1/engine.py` — the animation engine (characters, props, audio helpers). Shared by all seasons.
- Season 1 lives in `s1e1..s1e10/`. Season 2 shared assets in `s2/` (bg); create episode folders `s2e1/ … s2e10/` (same `sSeE` naming).
- `movie/` — tools that join a season into one long video (hook + character intro + episodes).
- `promo/` — season-2 trailer work in progress.
- `voices/` — voice guide + clean samples for cloning.
- `docs/` — brand canon, production pipeline, status, season bibles. Future new character look + «فلتر سوسن» transition: `docs/new_look_plan.md`.

## Quick setup (any location — Linux cloud session or the user's Windows PC)
Scripts are path-independent: each finds the repo root via `s1e1/paths.py` (exports `ROOT`, `DELIVERY`). No symlinks.
```bash
git clone https://github.com/Eslamfoka/Stickman.git && cd Stickman
pip install numpy pillow          # + ffmpeg on PATH
bash setup.sh                     # only creates delivery/{yt,tt,trend} (override with NANAA_DELIVERY)
```
Rendered MP4s are not included (too big) — re-render with `cd s1eN && python epN.py` (ep1 = `ep.py`). Stills: `python epN.py stills 8 45`.
- New scripts: start with the same header line the others use (`sys.path.insert(... "paths.py" ...); from paths import ROOT, DELIVERY`) **before importing PIL**, use `ROOT + "/..."` for every path, and `encoding="utf-8"` on every text `open()` (Windows defaults to cp1252).
- Windows: Arabic shaping needs FriBiDi — `tools/win/libfribidi-0.dll` (MSYS2 ucrt64 build), put on PATH by `paths.py`. Engine font = bundled `brand/fonts/DejaVuSans-Bold.ttf`. Use list-form `subprocess` args (no `shell=True` with single quotes). Command name: `python` on Windows, `python3` on Linux — never call either from inside scripts (use `sys.executable`).
- The user works from both the Windows PC and the phone app (cloud Linux session): every change must keep running on both.
