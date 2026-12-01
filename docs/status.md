# Status — last updated 2026-11-12 21:45 (S2 MOVIE delivered · new series «ميكروفون توتة» started)

## Latest (2026-11-14) — stats review
- **14/11 evening — first videos on the Hook rule (test vs the old sketches):**
  - «يوميات» «متسجّلة باسم إيه؟» `daily/09` (Bandaq + Aziza, 41 s) DELIVERED 17:16 → post 14/11 19:00 FB+IG+Shorts. Item `daily_e07`.
  - NEW SERIES «مين الكداب؟» `kaddab/NN/` (1-min standalone whodunit, 3 numbered suspects, answer opens the next case). Case 1 «الزرعة المكسورة» → post 14/11 22:00. Item `kaddab_e01` (badge «قضية جديدة», no episode number on covers). Answer of case 1 = زلطة (no power → no lamp); Shatta's mud = football (red herring).
  - Engine: arm poses phone/salute/phonesal + smooth blended arms (arms=(from,to,u)); ep files use arms_at() schedules + idle weight shift. Motion-graphics (rubber-hose) A/B test still TODO.
  - Rejected: «البسبوسة» (daily/07). Draft: «إيد الرسام» (daily/08). Ideas list in docs/ideas.md (stickman research) + couple ideas (عيد الجواز، الريجيم).
  - S3 «ليلة التماثيل»: produce later, air AFTER S2 (from 4/12) — it depends on S2 (key, drawer, pharaoh shadow).
  - Measure both at 48 h in docs/stats.md vs «الأرض لسه مبلولة» (skip rate, avg watch, % at 3 s / 8 s, comments).
- User sent IG/FB/YT stats → `docs/stats.md`. NEW standing «Hook rule» in docs/directing.md (first word ≤0.5 s, on-screen HOOK_TEXT, cold open on the best beat, sketches 25–35 s, log stats at 48 h). Pending user OK: drop the cover-first frame on IG/TikTok.
- S2E5–E10 already delivered (user asked again 14/11). Calendar is empty after 18/11 → next: new sketches with the Hook rule.

## Latest (2026-11-12 evening)
- **S2 movie DELIVERED** «عمارة نعناعة م2 - سر البدروم (الفيلم كامل).mp4» (21:28, 280 MB). Pipeline `movie/s2/`:
  `bash movie/s2/render_all.sh` (horizontal-only render of every S2 ep → s2eN/movie_src.mp4, ~65 min on 2 CPUs) →
  `python movie/s2/movie.py all` (segs = titles / puzzles / follow CTAs + phone inserts / endcards / «لغز امبارح» to camera cut;
  hook 23 s; title card; assemble + `final_encode` crf 26 + DENOISE → <400 MB; writes `movie/s2/chapters.txt`).
  Ep10's season-end card «الموسم التالت قريباً» is kept as the movie ending. No character intro (S1 had one) — optional later.
  Publish item `nanaa_s2_movie` (2026-12-05 18:00, YT + FB video, chapters in the description), thumbs + captions HTML made.
- **Season 3 «ليلة التماثيل» PAUSED** (user): publish S2 first; start a second series to run alongside «عمارة نعناعة».
- **New series «ميكروفون توتة»** (user idea): Tota the reporter asks one question → flipped punchline → trademark laugh at the end
  (original laugh in the spirit of محمد ثروت, not his voice). Laugh rotation: ep1 شطة → ep2 زلطة → ep3 توتة → repeat.
  Ep1 «السجاير والعربية» (smoker = عم بندق, NOT the kids): script `mic/01/script.md`; pronunciation test sent
  (flow 9QwM1UhhHsYogaHwMAYZ, gen jwvG8E1rGMBnmzaIFjJD, 24 items, 23–24 = laugh options) → all approved after fixes; lines P01–P17 approved.
  Animation DONE: `mic/01/ep.py` (58 s; street loc with Bandaq's drawn Fiat 128 painted over the parked car, mic prop, facts chips,
  calculator cards + «1,095,000 جنيه!», dream bubble «موديل 2026», crickets beat, Shatta laugh with NEW engine expr "laugh").
  Rendered mic/01/mic01_h.mp4 + mic01_v.mp4 (+ mix.wav). Publish item `mic_e01` (24/11 15:00), thumbs + captions HTML done.
  DELIVERED 2026-11-12 23:35: delivery/mic/ YT (58 s, 29 MB) + «(تيك توك وريلز وشورتس)» cover-first vertical (11 MB) + thumbs + captions HTML.
  Laugh rotation next: ep2 = زلطة.
- **«يوميات شطة وزلطة» 01 «التلاجة» DELIVERED 2026-11-13** (38.6 s): user's own script (`daily/01/script.md`), lines Shatta/Zalata/Bandaq,
  ending = Bandaq's laugh. New canonical location «سلم عمارة الجيران» `daily/bg/stairs_jeeran.png` (side view; plaque «الدور 10» drawn in code).
  Bandaq: galabeya hem held in his teeth while climbing (NEW engine option `CH["bondo2"]["hem"]=True`), drops it to talk; he stands lower on the stairs.
  `daily/01/ep.py` → delivery/daily/ YT + cover-first vertical; publish item `daily_e01` (25/11 15:00), thumbs + captions done.
- 2026-11-13: sketch series never say «الحلقة N» (user) — mic01/daily01 re-rendered + renamed (no number). Fridge B01 → «ليكم عندي خبرين» (user).
- **يوميات «بص على رجلي» DELIVERED 2026-11-13** (36.6 s): أستاذ فهمي teacher, crowded class (Tota, Abdo, 6 generic kids `kid0-5`), reactions on every line,
  ending = stand-up style audience laugh (SFX) + Shatta/Tota/Abdo laughs. New location `daily/bg/classroom.png`; engine pose `CH[who]["legup"]`.
  `daily/02/ep.py`; publish item `daily_e02` (26/11 15:00).
- **يوميات «بابا في المستشفى» DELIVERED 2026-11-13** (~64 s): user's script (classic joke). 4 «days», each opens on a CU of a code-drawn wall clock
  racing later (8:05→8:45) + day title; knock off-screen left → class turns → Shatta walks in; two-shots Fahmy+Shatta (Zalata listening at edge);
  escalating class reactions (aww SFX → glances → groan + Zalata counting ١٢٣ «٣ أيام؟!» → frozen silence + cricket); F08 shout with shake,
  Shatta runs out back-to-camera; ending = audience group laugh (3 shots). `daily/03/ep.py`; publish item `daily_e03` (27/11 15:00).
- **يوميات «الواجب» DELIVERED 2026-11-13** (36.9 s): user's idea (classic joke). Hook = Fahmy smashes the stick on the front desk «طاخ!»;
  class panic (papers flying, Shatta proudly raises his notebook, Zalata calm); Fahmy patrols → Zalata raises his hand (NEW engine poses
  `raise`, `clap`/`clap2`); trap question in two-shots; Fahmy's speech to the class (nods, Tota claps); «أصلِ انا معملتش الواجب» + glasses glint;
  freeze + cricket, Fahmy speechless (mouth opens/closes, stick up/down, eye twitch, stammer, steam) → audience laugh 5 s (user: max 5 s, audience on top).
  Laugh mix rule (all sketches): GROUP mixed at dialogue RMS +2 dB. `daily/04/ep.py`; publish item `daily_e04` (28/11 15:00).
- **يوميات «الأرض لسه مبلولة» DELIVERED 2026-11-13** (50 s): user's script (classic joke). NEW recurring character **خالتي عزيزة** (Bandaq's wife,
  engine `aziza`: tarha + fuchsia galabeya + earrings, voice Dv1UgcydoyiSg2fH2eq8) and **الظابط** (engine `officer`: black uniform + police cap,
  voice C1WaRk8H5lP4Jvv5OfTN). Lobby (mop swipes, wet-floor shine, bucket dunk + splash, cold tint for the scary smile, slipper print «تششش!»,
  scream with radial speed lines + crash zoom + shake, Bandaq sweating) → black «تاني يوم...» → outside wall (s2e5 wall.png) Sawsan live with mic,
  LIVE badge + rising viewer count; officer glances nervously «مستنيين الأرض تنشف» → both laugh together + audience (5 s). `daily/05/ep.py`; item `daily_e05` (29/11 15:00).
  Thumb badge pill now grows with long sketch names (build.py).
- **يوميات «آخر يوم» DELIVERED 2026-11-13** (28 s): user's idea (classic joke). Lobby: Bandaq SITS on a code-drawn dikka (seat plank + legs drawn
  over him, shins below = sitting trick for galabeya characters), chin in hand, sigh «هـــه...»; Shatta comes down whistling (♪ notes, whistle cut
  when he sees him); sepia thought-bubble flashback of Aziza (arms crossed → turns her back «هِمّ!»; line reworded by user to «مش هتكلم معاك»);
  Shatta claps «أسبوعين راحة!»; Bandaq «النهارده آخر يوم!» plain sad (user: crying was over the top → calm re-take, single tear, fountain removed) → Shatta's laugh + light audience (5 s). User: no rain-cloud gag,
  no extra tag. FIX: first cut had «أسبوعين راحة من غير خناق» glued to the laugh (heard after «آخر يوم») — recut at the real gap (6.72 s). `daily/06/ep.py`; item `daily_e06` (30/11 15:00).
- **PUBLISHING (user, 2026-11-13):** the 7 sketches went out on **Facebook + Instagram only**: «السجاير والعربية» published 13/11, «التلاجة» scheduled 13/11 22:00, «بص على رجلي» → «آخر يوم» scheduled 14→18/11 at 22:00 (with the Nanaa episode). + YouTube Shorts on the same dates (Shorts only, for views). Horizontal YouTube + TikTok not yet. Need new sketches from 19/11.
- Ideas bank: `docs/ideas.md` (التلاجة / أستاذ فهمي المدرس — user ideas 2026-11-12, to adapt).


## Where we stopped (2026-11-12)
- S2E5 «صفيح» DELIVERED (YT, TikTok, Reels, Shorts, thumbs, captions HTML `publish/captions/nanaa_s2_e05.html`).
- S2E6 «الأسطوانة» DELIVERED (YT, TikTok, Reels, Shorts 2:19, thumbs, captions HTML `publish/captions/nanaa_s2_e06.html`).
- S2E7 «فهمي التايب» DELIVERED (2:17; YT 50 MB, TikTok/Reels/Shorts 2:16 cover-first, thumbs, captions HTML `publish/captions/nanaa_s2_e07.html`). `s2e7/ep7.py` = found-footage phone video, thumps + crack + dutch, first audience VOTE, blackout eyes-only, torch beams, corridor POV, empty robot spot (dust-free patch + drag marks + antenna bulb), van + Pasha's cigar ember. Delivery: concat h/v parts + mix.wav → reels/shorts = phone_ig/phone_yt overlaid at the phone window (62.292–66.25) → tiktok_cut (title 6.98–8.98) → final_encode.
- S2E8 «ليلة البدروم» DELIVERED (2:10; 23 lines K01–K23 approved; YT + TikTok/Reels/Shorts cover-first + thumbs + captions `publish/captions/nanaa_s2_e08.html`). `s2e8/ep8.py`: new canonical set `s2e8/bg/tunnel.png` (`loc("tunnel")`), Shatta's crawl (mouse + Abdo torch freezes), antenna-plug insert, «رشدي؟! / أنا عبده!» gag, first chase, basement night→dawn time-lapse with the sun beam on the CRESCENT tile (Ep9 answer = الهلال), tiles insert, Pasha's ringed hand + reveal. Engine: `draw_safeeh(..., antenna=False)`, held "antenna". Safeeh voice filter now in repo: `s2/robot_fx.py`. Phone window 110.958–113.417, title 6.96–8.96.
- S2E9 «الصندوق» DELIVERED (1:59; 25 lines M01–M25, M13 = reused S2E8 K10). `s2e9/ep9.py`: car hook (box on the Pasha's lap), plan-board insert, Sawsan live POV, speaker under the seat (red LED + robot voice), heist on the night street, empty box + Season 3 tease (old photo: young Roshdy + sheet-covered figure with a pharaoh crown; key tagged «الدور الأخير» = the closed top floor, S3 «ليلة التماثيل»), Roshdy's letter voice-over, radio hint, loader cliff. Change vs the season plan (user OK): the KIDS get the box back and find it empty; the Pasha orders the loader → demolition at dawn.
- **S2E10 «أغنية العمارة» (FINALE) DELIVERED 2026-11-12 19:00** (1:56; 21 lines N01–N21; `s2e10/ep10.py`; YT 52 MB + TikTok/Reels/Shorts 1:55 cover-first + thumbs + captions `publish/captions/nanaa_s2_e10.html`; publish date 2026-12-03). SEASON 2 COMPLETE (10/10).
- NEXT (not asked yet): Season 2 movie (`movie/` pipeline like S1), Season 3 «ليلة التماثيل» script (see the decisions below), YouTube uploads backlog.
  - Season 3 decisions (user): statues stay INSIDE عمارة نعناعة in the closed «الدور الأخير»; S3 Ep1 = football flies into that floor → locked → kids remember the S2 key → take it from Nana's drawer → open → statues. See `docs/seasons/season3_tamaseel.md`.
- New standing rules today (CLAUDE.md 7–8 + docs/directing.md checklist): episode checklist applied automatically after voice approval; **locations fixed** (`docs/locations.md`, `s1e1/locations.py`); captions always as HTML with copy buttons; follow CTA after the puzzle (rotate characters: E5 زلطة, E6 شطة, E7 توتة…).
- Song «أغنية العمارة»: take 2أ chosen (`s2/music/`).
- Next episodes: E7 «فهمي التايب» → E10, each must beat the previous one.

## Season 2 — Ep5 «صفيح» (2026-11-12)
- ElevenLabs connector = the NEW paid account (workspace d59b5261…), flow `F8vbDWj8zsb2EVQ1DhIh` (all S2E5 gens in `s2e5/gens.txt`).
- Script `s2e5/script.md` (27 lines G01–G27, all approved after fixes), audio `s2e5/audio/GNN.mp3` (Safeeh = Roshdy clone YGNy… + robot filter B; G17 tape fx; G27 phone fx).
- New in `s1e1/engine.py`: `draw_safeeh()` (tin robot, eye red/green, mouth grill, chest drawer + tape, reach) and `draw_back()` (characters walking away, back of head). `brand/pro.py` figure() supports "safeeh".
- New bgs: `s2e5/bg/studio_nosheet.png` (studio with the sheet on the floor), `wall.png` (outside wall + basement window), `carday.png` (Pasha's car by day).
- `s2e5/ep5.py` (2:23): hook sheet falls → chase → clock turned to 3 = eyes red→green → «رشدي؟» scan POV → chest tape riddle → puzzle → Zalata follow CTA (phone insert with the real profile screenshot `brand/follow/*.png`, per platform: H=yt, TikTok=tt, `python ep5.py phones` → phone_ig.mp4 / phone_yt.mp4 for Reels/Shorts) → alarm → goodbye → corridor false scare (claw on Shatta's shoulder) → kids climb the stairs with their backs to camera → Safeeh under the window → Abdo's face → Abdo calls the Pasha → eyes back to RED.
- Ep5 puzzle: فزورة رشدي «أنا فوق الكل ومليان مية بس عمري ما شربت» → Ep6 answer: خزان المية على السطوح. Cliff: Pasha «يبقى هو المفتاح. هاته.» + Safeeh's eyes red.
- Publish item `nanaa_s2_e05` (2026-11-28 21:00) in `publish/build.py`, thumbs made.
- **Ep5 DELIVERED 2026-11-12**: delivery/s2/ «… الحلقة 05 - صفيح» (يوتيوب 64 MB / تيك توك / ريلز انستا وفيس / شورتس يوتيوب 2:21) + thumbs + captions txt.
  Render recipe: `python3 ep5.py audio` → `part 0 2` & `part 1 2` → concat → mux mix.wav → `python3 ep5.py phones` (phone_ig/phone_yt) → overlay those on v at the phone window → tiktok_cut --cut <title> (see the shell steps in the session; title 7.02–9.02, phone 85.21–88.79).
- Original song «أغنية العمارة» (الست بهية) via ElevenLabs Music: `s2/music/` (v1 + v2 takes أ/ب after the user's pronunciation notes; waiting for his pick). Use a snippet in Ep6 flashback, full song in Ep10.
- **Ep6 «الأسطوانة»**: script `s2e6/script.md` (23 lines, all approved), audio `s2e6/audio/HNN.mp3`; new bg `s2e6/bg/roof_day.png`. NEXT: write `s2e6/ep6.py` (template `s2e5/ep5.py`) following the Episode checklist in docs/directing.md.

---
# (older) Status — 2026-11-09 (second Claude account, new ElevenLabs workspace)

## Season 2 progress
- Plan merged (record + robot «صفيح») → `docs/seasons/season2_sirr_elbadroom.md` (approved by user).
- All 8 S1 voices re-cloned + الباشا + عبده designed on the new account (IDs in `docs/production.md`). صفيح = Roshdy clone + robot filter. Account is at its 10 custom-voice limit.
- **Ep1 «باب البدروم» DONE & delivered** (2:34, 32 lines). Script `s2e1/ep1.py` (render: `python3 ep1.py part 0 2` & `part 1 2` in parallel → concat → `python3 ep1.py audio` → mux; YT file re-encoded crf 24 to stay < 400 MB). Lines/plan in `s2e1/script.md`.
- **Ep2 «الصوت اللي تحت الأرض» DONE & delivered** (2:36, 29 lines). `s2e2/ep2.py` — new: one unified lobby set (morning.png) with day/night time-lapse (`tl=`), walk-ins from the street door with depth scaling (`walk_to`), exits out of frame, camera pans following kids, bedroom set `s2e2/bg_bedroom.png` (real-player/club posters painted over), window POV, street set with the Pasha silhouette (`draw_pasha`), walkie prop, headlight sweep. User feedback for all future eps: realistic continuity (nobody pops in), more thrill, fewer characters is fine.
- Ep2 puzzle: «السبعة اللي بتستنى الجوابات» → answer in Ep3: صندوق بوستة شقة 7 (glint easter egg already shown at ~29 s). Ep2 cliff: Pasha («أيوا يا عبده... الولاد ابتدوا يدوروا. لازم نسبقهم» / «هاخدها ولو بالعافية») saw Shatta at the window. Tota's phone is recording in the vent all night → Ep3 can open with what it recorded.
- **Ep3 «الباشا»** (3:12, 32 lines E01–E32, NEW ElevenLabs account) — `s2e3/ep3.py`, script+shot list `s2e3/script.md`. New: phone-playback insert (`phone_card`), old photo insert with flip (`photo_card`), POV through the street-door glass on a generated day street (`s2e3/bg/street_day.png`, `glass_frame`), phone-camera POV (`phone_ui`), Pasha full body with fedora+cigar, Abdo with bump stars, street-door leaf that opens, stairs set for entrances (`stairs_1080.png`), plant&payoff key insert, night theft, dutch angle. Follows `docs/directing.md`.
- Ep3 puzzle: «مين في الموسم الأول كان بيقول "أيوا يا باشا" في التليفون؟» → answer in Ep4: فهمي. Ep3 cliff: Abdo has the basement key (it was in the doorman's pocket all along) + red light under the basement door.
- **Ep4 «النزول»** (2:29, 26 lines F01–F26) — `s2e4/ep4.py` (built from ep3 pieces). New sets generated: `s2e4/bg/studio.png` (secret studio, clock at 12, sheet in the right corner, poster of a 1950s singer = الست بهية for Ep6), `corridor.png` (vault door with wheel), `carin.png` (Pasha's car at night; seat cushion re-pasted over the characters so they sit). New: flashlight beams (dark-set composite), slow-mo keys insert, padlock/key insert, wheel insert, lights flicker-on reveal, flashlight scan inserts, reel-to-reel spin, sheet wobble + red eyes.
- Ep4 puzzle: «الساعة الواقفة في الاستوديو على كام... وليه؟» → Ep5 answer: 12 = the timer that plays the tape every night. Cliff: صفيح under the sheet (red eyes).
- Next: Ep5 «صفيح» — design صفيح's voice (robot) + draw `safeeh` in the engine; template `s2e4/ep4.py`.

---
# (older) Status — 2026-11-08 (end of session on the first Claude account)

## Done
- Season 1, episodes 1–10: rendered and delivered (YouTube horizontal + TikTok vertical). Scripts: `s1eN/epN.py` (ep1: `s1e1/ep.py`).
- Voices guide + clone samples: `voices/` (also on the user's PC in `D:\ستيك مان\عمارة نعناعة - سر الدور السابع\الأصوات`).
- Full-season compilation «الفيلم الكامل» v1 (13 min) delivered: all episodes joined with titles/endcards/recaps/puzzles removed (`movie/plan.py` = cut list, `movie/cut_segments.py`).

## Recently finished
1. **Movie v2** — DONE and delivered (14:24). User asked: a hook (≥10 s) at the very start, then an animated character introduction (each character introduces himself + catchphrase), then the series.
   - Hook: `movie/hook.sh` (8 clips, 17.7 s) — built.
   - Title: `movie/title.py` → `movie/seg/title.mp4`.
   - Character intro: `movie/intro/intro.py` (lines in `movie/intro/audio/*.mp3`, all approved by the user; Shatta's line was re-done to «أَنا شَطَّة! مَفِيش حاجَة بِتْخَوِّفْنِي... إِلّا العَتْمَة شُوَيَّة. ثِقُوا فِيّا المَرَّة دِي!» because «أشجع» was mispronounced). Renders `intro.mp4` (~60 s): 7 character cards + Roshdy silhouette teaser + group shot.
   - Assemble: re-render all episodes (if MP4s missing), then `python3 movie/cut_segments.py`, `bash movie/hook.sh`, `python3 movie/title.py`, `cd movie/intro && python3 intro.py`, `bash movie/assemble.sh`. Order = hook → title → intro → episode segments (the old v1 put the title after ep1's cold open; v2 does not).
   - Deliver with SendUserFile (must be < 400 MB; assemble.sh caps bitrate → ~300 MB).
2. **Season-2 trailer** — DONE: `promo/promo.py` → «اعلان الموسم التاني - سر البدروم.mp4» + «(تيك توك).mp4» (~57 s).
   Structure: CCTV basement (shadow, knocks) → glitch → Sawsan «عاجل» live news (knocks behind her, she freezes) → «الإرسال اتقطع» color bars → Roshdy's letter in 5 short lines (voice rc7ifJWKsgf7jZ0iZR8X, light echo) over letter / sepia flashback / building at night / dark lobby / light under the basement door → fast CUs Nana, Shatta, Zalata with rising knocks → CCTV: basement door opens, Shatta's face pops into the lens screaming → title «عمارة نعناعة — الموسم التاني — سر البدروم — قريباً».
   Lines (all approved): SW1 «عاجِلْ... عاجِلْ يا مُتابْعِين! بَعْد ما مِسِكْنا أُسْتاذ فَهْمِي... فِيه صُوت جايّ مِن البَدْرُوم!» (NOT «خبر عاجل» — read as «خبرٌ»), SW2 «...إِيه دَه؟», RO1 «نَعْناعَة... يا أُخْتِي.», RO2 «لَوْ الجَواب دَه وِصِلِك... يِبْأَى العِيال عِرْفُوا السِّرّ.», RO3 «بَس فِيه سِرّ تانِي... أَكْبَر بِكْتِير.», RO4 «تَحْت... فِي البَدْرُوم.», RO5 «افْتَحُوه... بَس ما تِفْتَحُوهُوش بِاللِّيل.» (NOT «أوعوا»), NA1 «مَحَدِش هَيِنْزِل البَدْرُوم!», SH1 «ثِقُوا فِيّا... المَرَّة دِي بَجَد!», ZA1 «احْتِمال نِرْجَع: خَمْسِين فِي المِيَّة.»
   «الإرسال اتقطع» is on-screen text only (spoken it became «اتقطاع»).

## Next
- **Season 2 «سر البدروم»** — plan is READY in `docs/seasons/season2_sirr_elbadroom.md` (truth, villain «الباشا» + «عبده», 10-episode table, Ep1 draft script with risky-word list). Steps:
  1. Summarize the plan to the user in Egyptian Arabic, get his notes/OK.
  2. Design voices for الباشا and عبده (descriptions in the plan; 3 previews each; user picks).
  3. Ep1: pronunciation test → generate lines → animate (use `s1e10/ep10.py` as template; put files in `/home/claude/s2e1/`, backgrounds from `s2/bg` + season-1 bgs) → render → deliver.
  4. Engine already has `pasha` and `abdo` characters (`s1e1/engine.py`).

## Assets index
- Backgrounds: `s1e1/bg` (living, bedroom, lobby, stairs), `s1e2/bg/door7.png`, `s1e5/bg/fahmy_raw.png`, `s1e6/bg/roof_raw.png`, `s1e8/bg/apt7_raw.png`, `s1e9/bg` (window, flash, well), `s1e10/bg` (basement, morning).
- SFX per episode in `s1eN/sfx`. Synth SFX (knock, boom, sting, tock, powercut, drone) in engine.py.

## Trend «أزمة منتخب العمارة» — DONE (2026-11-10)
6 parts (trend/01/part1..6.py, shared kit.py with cinematic transitions) + movie (trend/01/movie.sh, 4:15). All delivered (H + V).
Next: Ep5 «صفيح» of عمارة نعناعة (design robot voice + draw `safeeh`), then other series toward the 1-month buffer.

## NEXT (2026-11-11) — Brand intro video «تعالوا نعرّفكم على عيلة شطة وزلطة» (~45s, H + V)
User approved the idea. Pin it first on every platform (YouTube channel trailer).
- 0-3s logo burst; Shatta runs in: «استنى استنى! انت لسه ما تعرفناش؟!»
- 3-4s per character, motivated entrance + big name card + one-liner:
  شطة «أنا شطة… ثقوا فيّا!» (something falls behind him) / زلطة «احتمال إنك تحبنا: مية في المية» /
  توتة «أنا أذكى واحدة هنا… بس محدش بيسمع كلامي» / نعناعة «اللي هيعمل دوشة… الشبشب جاهز» /
  quick: سوسن «عاجل!»، عم بندق، فهمي، الباشا، عبده
- End: everyone in one shot + series list «عمارة نعناعة • يوميات • ترند الأسبوع» + «تابعونا… حلقة جديدة كل يوم».
- Reuse movie/intro/intro.py as a base; brand v2 style (Lalezar logo, brand/pro.py helpers).
- Pronunciation test first (rule 1).

## Publishing status (2026-11-11)
- YouTube: trend ep1-2 published; ep3-4 scheduled Nov 11 22:00/22:30 KW (user). ep5-6, trend movie, nanaa s1 e1-2: files + text sent, user scheduling.
- FB+IG (Meta Business Suite): trend ep3-6 scheduled. TikTok: ep1 posted manually.
- Shorts series «يوميات»: user rejected first jokes (not funny). Waiting for user to send videos that make him laugh before writing new ones. Don't reuse Y101–Y303.
- Brand intro: lines I01–I07 generated → brand/intro/audio/ (review MP3 sent; waiting user OK). Next: write brand/intro/intro.py (H+V) reusing movie/intro/intro.py + brand/pro.py style.

## Update 2026-11-11 (evening)
- Brand intro video DONE: `brand/intro/intro.py` (36 s, H+V, end card «مين فيهم شبهك؟» + @shattawzalata). YouTube thumb made (thumb_intro). User publishing it (YT daily upload limit hit → needs channel Verify or wait 24h).
- TikTok cuts of trend ep3–6: first 0.5 s = episode cover (publish/thumbs/*_cover.jpg), title card removed (`ep*_vertical_tiktok.mp4`). New standing rule in docs/directing.md: first frame = hook or cover.
- Early stats (day 1): IG reels ~230–260 views with 0 followers; TikTok 30–36; YouTube long-form ~0–1 → push YouTube Shorts (vertical) for every episode.
- Meta: publish reels ONCE (Business Suite → FB+IG together); user had a duplicate FB reel to delete.
- All delivered files re-sent as 6 zips (delivery/pack/).
- Season 1 ep9–10 being re-rendered for the user (he only had 8); then season-1 movie (needs all 10 rendered → movie/assemble.sh steps above).
- Season 2: ep1–4 done; next Ep5 «صفيح».

## PLAN — smaller files, same quality (user request 2026-11-11)
- Problem: deliveries are big (YT eps 300–400 MB, near the SendUserFile 400 MB cap; >25 MB can't go over the device bridge).
- Fix: keep the fast `-preset veryfast` for the raw part renders, then do ONE final encode per delivered file with
  `libx264 -preset slow -tune animation -crf 22 -pix_fmt yuv420p -movflags +faststart` (+ AAC 160k). Flat cartoon frames compress
  2–4× better with slow preset + animation tune at the same visual quality. Check size/quality on one episode, then make it a shared
  helper (`publish/final_encode.py`) and call it from every epN.py mux / tiktok_cut.py.
- Optional later: x265 (HEVC) copies for archive only (platforms re-encode anyway; keep H.264 for upload compatibility).
- DONE 2026-11-11: `publish/final_encode.py` (preset medium + tune animation, crf 23) → S2 ep3 YT 370 MB → 132 MB, no visible change
  (main size cause = per-frame film GRAIN in finish(); softer/static grain would shrink files further — try on the next episode).
  `publish/tiktok_cut.py <vertical> <cover> <title_start> <title_end> <out>` makes the TikTok cut (0.5 s cover, no title card), same encoder.
  Shorts > 3:00: `tiktok_cut.py <v> <cover> <out> --cut a-b --cut x-end --speed 1.02` (S2 ep3 Shorts: cut title, 160.4–165.0 dusk, end card → 2:58).
  Title times: `python epN.py times` → "title" line (S2 ep3 38.51–40.51, ep4 20.13–22.13).
- Brand intro publish pack: `publish/build.py` item `brand_intro` (thumbs/brand_intro_yt.jpg + _cover.jpg, texts in schedule.md). Sent to user 2026-11-11.
  `python publish/build.py --only <id>` = thumbs for one item.
- S2 ep3 + ep4 rendered and delivered (YT + TikTok cut) into delivery/s2/.
- 2026-11-12: S1 Shorts/Reels versions for ep1–10 made (cover 0.5 s first, title card cut, all < 3:00) → delivery/s1_shorts/, sent to user.
  Title times used (S1): e1 9.06–12.06, e2 18.96–21.56, e3 6.4–8.7, e4 10.37–12.07, e5 11.59–13.19, e6 7.3–8.9, e7 8.81–10.41, e8 3.0–4.6, e9 6.56–8.16, e10 5.48–7.18.
- RULE (user, 2026-11-12): from Season 2 on, every episode is delivered as YT horizontal + TikTok/Reels vertical + YouTube Shorts (<3:00), the vertical ones with the cover as first frame.
- 2026-11-12: S1 vertical recap reel (85 s, no final-reveal spoiler, end card «الحكاية كاملة على يوتيوب») → `python movie/recap.py` (clip list inside), cover publish/thumbs/nanaa_s1_recap_cover.jpg. For TikTok on S1 movie day instead of the full movie (user: movie render paused).

## NEXT (agreed with user 2026-11-12, end of session)
- Publishing state lives in `publish/build.py` → `STATUS` (regenerate with `python publish/build.py --no-thumbs`). As of 2026-11-12: trend everywhere; S1 ep1–10 on TikTok/FB/IG; YouTube through S1 ep6; S1 movie on FB + recap reel on TikTok/IG/FB. Missing: YouTube S1 ep7–10 (+ Shorts ep6–10, thumbnail ep6), YouTube S1 full movie (re-assemble with movie/assemble.sh steps).
- Tomorrow: FINISH SEASON 2 «سر البدروم» (ep5 «صفيح» → ep10) so it can be scheduled too (S2 ep1–4 are scheduled-ready on the calendar 24–27/11).
- Then START A NEW SERIES to run alongside «عمارة نعناعة» (decide which of docs/series.md with the user).
- STANDING DELIVERY RULE for every new video: YouTube horizontal + TikTok/Reels vertical with the COVER as first frame (no title card) + YouTube Shorts (< 3:00, cover first) + thumbnails: `publish/thumbs/<id>_yt.jpg` (1280×720) and `<id>_cover.jpg` (1080×1920) via a new item in `publish/build.py` + captions/pinned comments for YT, Shorts, TikTok, IG, FB.
  Tools: `publish/final_encode.py` (small files), `publish/tiktok_cut.py` (cover-first cut, `--cut`, `--speed`), `python publish/build.py --only <id>` (thumbs).

## 15/11 midday — «مين الكداب؟» القضية 2 «الساعة تلاتة الفجر» (kaddab/02)
- FORMAT v2 (user, standing for the series): each case is STANDALONE (starts straight on the crime); the PREVIOUS case's answer + reason comes
  at the END (fast), then «لو ما شفتوش الحلقة اللي فاتت شوفوها» with that case's COVER on screen + like/follow/share. Word = «الفزورة» not «القضية» in the answer line.
- Clue must be VISUAL (Shatta's wet dripping hair + puddle) → «بصّوا كويس» → rewatches. Red herring insert (Zalata's toothpaste).
- Kunafa draft scrapped (user: not creative). Next: idea 3 «مين صوّر عزيزة وهي نايمة؟» then idea 1 «محكمة الشبشب».
- Pronunciation: «الفرشة» fails in every spelling (فُرشة/فُورشة/فُرشه/فرشة السنان) → avoid, used «المعجون». «صاحّيت» = open ص.
- Answer of case 2 (say it at the END of case 3): شطة — wet hair = he was the one in the bathroom.
- Engine: held="toothpaste".
- 15/11 16:59: user SCHEDULED kaddab_e02 on all platforms for 15/11 19:00.
- 15/11 17:20: daily/11 «فاكر يا بندق؟» DELIVERED (20 s). Aziza line changed to «طلبتني للجواز» («اتقدّمتلي» fails in every spelling). NEW location «أوضة بندق وعزيزة» (daily/bg/bandaq_room.png) + code sofa. Item daily_e09 (placeholder 16/11 19:00 — waiting for user's time). Bandaq line B1 sent with the review; user approved Aziza explicitly.
- 16/11 00:35: EG_TAGS added to all captions (build.py eg()); default slot 21–23 Cairo (=22–00 Kuwait); kaddab_e02 corrected to 18:00 Cairo (user scheduled 19:00 Kuwait); daily_e09 placeholder 16/11 21:00 Cairo.

## 16/11 afternoon — «مين الكداب؟» القضية 3 «مين صوّر عزيزة؟» (kaddab/03) DELIVERED
- Location = «أوضة بندق وعزيزة» (daily/bg/bandaq_room.png, 3 PM light). Cast: Aziza (accuser, phone + slipper), Tota (narrator + magnifier), suspects 1 شطة (football, sweaty, can't stop laughing = red herring), 2 زلطة (group admin, glasses glint = red herring), 3 عم بندق (LIAR).
- Clue = the photo itself (code-drawn `make_photo()`): Aziza asleep mouth open + drool, the pillow next to her EMPTY and his side of the blanket thrown back → Bandaq wasn't asleep beside her. Never pointed at; the magnifier reprise sweeps the whole photo.
- New vs case 2: generic group-chat phone insert (own design, seen counter 3→47, 😂 reactions, the time «3:00 م» circled), full-screen photo, magnifier reprise on «بصّوا على الصورة كويس», badges light up on «واحد/اتنين/تلاتة», slipper glare gag + short audience laugh, door opens for the suspects' entrance.
- Pronunciation: «بعتّها» fails (any spelling) → «نَزِّلْتَها» (user pick). Lines approved; C1 reused from kaddab/02. Gens in kaddab/03/gens.txt (flow 9Coajj0eRkTbNCGxjnuT).
- Item `kaddab_e03` — user SCHEDULED it 16/11 20:00 Kuwait (19:00 Cairo) on YouTube + Shorts + FB + IG + TikTok, thumbs + captions HTML done. 47.5 s.
- ANSWER (say it at the END of case 4): عم بندق — his pillow in the photo was empty. Next case per user order: idea 1 «محكمة الشبشب».

## 16/11 evening — «يوميات» «لازم جوزك يفسّحك» (daily/13) DELIVERED (21.6 s)
- User script (Bandaq on the sofa + Aziza back from the doctor). Same room + same code sofa as daily/11. Lines approved: B1 «قالْلِك» (kasra — he talks to a woman; «قالِّك/أَلِّك» read as masculine), A2 «بقى» without diacritics («بَأَه» rejected).
- New: door-opening entrance with the prescription, sepia thought bubble = clinic + Dr. Zalata (callback to daily/10), prescription insert «عيادة د. زلطة — فُسحة / خروجة / أسبوع على الأقل!» + stamp, newspaper acting (down on B1, up after the punch), hearts popping, frozen face + cricket, audience laugh 3 s.
- Item `daily_e10` — user SCHEDULED it 16/11 23:00 Kuwait (22:00 Cairo) on all platforms, thumbs + captions done. daily/12 «الفطار» still not produced.

## 16/11 night — «يوميات» «خدمة الغرف» (daily/14) DELIVERED (28.9 s)
- User script (ref stick ziko "hotel service"). NEW canonical locations: «أوضة الفندق» daily/bg/hotel_room.png + «ريسبشن الفندق» daily/bg/hotel_desk.png (desk/bell/red phone in code) — added to docs/locations.md.
- Shatta = receptionist (`shattarec`: maroon vest + bow tie). Aziza: back view yanking the stuck window (draw_back arms up + rattle), front CU on «أنا هنطّ». Bandaq calm on the bed, rotary phone + curly cord; dial clicks → ringback J-cut → reception phone rings → pick-up.
- Pronunciation: «بِتْحاوِل» (kasra, about a woman). AZ0 «سيبني... أنا هنطّ!» = Claude's added hook line (user kept it).
- User 22:11: END ON SHATTA'S REACTION, then the audience laugh over it (done: crash-in on his shocked face + sweat, laugh 3 s, then endcard «منشن صاحبك اللي شغال خدمة عملاء!»).
- Item `daily_e11` — user SCHEDULED it 17/11 23:00 Kuwait (22:00 Cairo) on all platforms.

## 16/11 late night — «مين الكداب؟» القضية 4 «مين قطع النور؟» (kaddab/04) DELIVERED (45.2 s)
- User rejected «محكمة الشبشب» (2 versions) → picked «مين قطع النور؟» from Claude's list. Style: whole case in the DARK lobby (canonical morning.png graded), Tota's torch spot picks each speaker, lights flicker back on at the question card.
- Clue (layered): meter box painted red this morning + sign «احترس... الدهان طري» + red fingerprint on the switch (insert). Bandaq has paint + brush but EXPLAINS it; Zalata "never came down" yet a red dot on his fingertip. ANSWER for the end of case 5: زلطة.
- Pronunciation: «قَطَع» chosen (أَطَع also OK), «دَهَنْتْ» (open ه, he talks about himself — user). A1 = case-3 answer with the photo (kaddab/04/photo3.png) + empty pillow circled. C1 reused.
- Item `kaddab_e04` — user SCHEDULED it 17/11 20:00 Kuwait (19:00 Cairo) on all platforms (confirmed by FB screenshot 17/11). FB queue 17/11 (Kuwait): 20:00 kaddab_e04 · 21:00 «بابا في المستشفى» (daily_e03, user moved it from 22:00) · 22:00 nanaa_s1_e05 · 23:00 daily_e11.

- 17/11 FB queue per user (Kuwait): 8 PM kaddab_e04 · 9 PM daily_e03 · 10 PM nanaa_s1_e05 · 11 PM daily_e11. daily_e05 «الأرض لسه مبلولة» was already published 15/11 (user swapped it with daily_e03).

## 17/11 — «يوميات» «الفطار» (daily/12) DELIVERED (21.6 s) — for 18/11
- User script. Same «أوضة بندق وعزيزة» (morning) + code-drawn bed = the SAME bed as the case-3 photo (brown headboard, pink pillow, floral pink blanket), side view, headboard left.
- Aziza lying = her standing figure rotated 90° around the hip on a padded 3x layer (else the head clips) → sits up in 0.28 s on «هتجوّز عليكي». Rendering is slow (~10 min for part 0) because of the padded rotation.
- Beats: begging (clap), stomach growl insert, CU on her shut eyes + zzz, slow push «لو ما قمتيش…» + crash «هتجوّز عليكي!» + sting, eyes pop, she shoots up with hearts, his stunned face + cricket + audience laugh, endcard «منشن مراتك اللي هترد كده!».
- Item `daily_e12` — user SCHEDULED it 18/11 23:00 Kuwait (22:00 Cairo) on all platforms. User asked for TWO videos for 18/11 — second one still to choose (case 5 or a new يوميات).

## «مين الكداب؟» ideas bank (user, 17/11)
- ✅ NEXT = case 5 «مين بعت جواب غرامي لعم بندق؟» (user picked 17/11 14:59).
- 💾 SAVED for later (user liked it): «مين بعت الفويس على جروب العيلة؟» — a voice note mocking Nana on the building group; the clue is a SOUND in the voice note's background (cat meow / kettle whistle) that only one suspect was near. First audio-clue case → rewatch value. (User started adding a condition: «بس انا عايز…» — message cut, ask him.)
- unused: «مين صرف الفلوس من الظرف؟» (chips + juice in the liar's hand), «مين أكل حلة المحشي؟» (rice grain on the mustache), «مين لبس جزمة نعناعة الجديدة؟» (mud prints). Rejected: «محكمة الشبشب» (2 versions), «مين كسر التليفزيون قبل الماتش؟».
- Liars so far: c2 شطة · c3 بندق · c4 زلطة.

## 17/11 evening — «مين الكداب؟» القضية 5 «مين بعت جواب غرامي لعم بندق؟» (kaddab/05) DELIVERED (48.4 s) — for 18/11
- Narrator = Nana (magnifier); suspects 1 شطة (pen behind ear) · 2 زلطة · 3 توتة (LIAR, first time). Aziza: pink letter + slipper; Bandaq hands up, terrified; slipper glare + short laugh.
- Clue: letter «بحبك يا بندء» (pink pen, ء instead of ق); Tota holds her open notebook at her chest with «عم بندء» in the same pink pen (readable in her CU, tiny in the wide). Magnifier sweeps the letter on «بصّوا على الجواب كويس».
- Pronunciation fixes (user): «بَحَبَّك» (to a man), «ما اعْرَفْش», «ماكَتَبْتِّش» (shadda), «الكِتابَة» instead of «الإملا».
- A1 = case-4 answer (Zalata + red fingertip zoom bubble). C1 reused + case-4 cover.
- ANSWER for the end of case 6: توتة. Liars so far: c2 شطة · c3 بندق · c4 زلطة · c5 توتة.
- Item `kaddab_e05` — user SCHEDULED it 18/11 20:00 Kuwait (19:00 Cairo) on all platforms.

## 💾 SAVED for later (user 17/11 21:52): «ترند الأسبوع» — «م.م» (job-interview reel adaptation) → trend/02/script.md (full Arabic script approved, pron test + office bg generated but not reviewed).

## 17/11 night — «عزيزة في المطار» (trend/03, item daily_e13) DELIVERED (20 s)
- Adaptation of the user's passport-makeup reel: NO voices, SFX only (user). Aziza in full glam (code makeup layer: glitter shadow, lashes, red lips, blush, mole, gold hoops) → passport photo = plain Aziza → canonical «الظابط» eye-darts photo/her → taps the photo → wipe-off montage (each item fades with tissue + sfx) → side-by-side match ✔ → STAMP «دخول مقبول» → brand end card (logo + @shattawzalata + like/follow/share) per user.
- NEW location «جوازات المطار» added to docs/locations.md. Item `daily_e13` (placeholder 19/11 21:00 Cairo).

## «مين الكداب؟» القضية 6 — «مين كسر شباك عزيزة؟» (19/11)
- `kaddab/06/` (ep.py, script.md, gens.txt). Narrator Tota. Liar = **عزيزة (3)** — glass fell OUTSIDE (window CU outer ledge + street pavement insert `s2e3/bg/street_day.png`), red herrings: Shatta's football, Zalata's ladder. Answer goes at the end of case 7.
- A1 = case-5 answer (Tota: «عم بندء» in her notebook = same mistake as the letter), papers side by side with the ء circled.
- New tricks: harder puzzles = the liar is the "victim" + 2 visible red herrings + a logic clue (not a written one). User wants harder cases from now on; source ideas = classic detective-riddle tricks (Krumbo / viral riddles) re-written with our characters — take the trick only, never the script.
- Item `kaddab_e06` — user SCHEDULED it 19/11 20:00 Kuwait on all platforms.

## «م.م» (مقابلة الشغل) — DONE 19/11 → item `daily_e14` (placeholder 20/11 21:00 Cairo)
- `trend/02/` ep.py, audio L01–L21 (trimmed; originals in pron/orig), gens.txt. User fixes: «منصور محمود» (not مرسي), «الوظيفة» (not الشغلانة), punchline «مجنون مية مية!» (not «مخ مضروب»).
- NEW location «مكتب الشركة» trend/02/bg/office.png (docs/locations.md). Gags: «م.م» badge pops + ding on every م.م, interview form insert + «مرفوض» stamp on «هنبقى نكلمك», end on Shatta's frozen grin + audience laugh, endcard «منشن صاحبك اللي عنده م.م!».
- Still saved: «مين بعت الفويس على جروب العيلة؟» (kaddab) + «أول مقابلة» (اسمي كريم) sketch idea (19/11).

## «مين الكداب؟» القضية 7 — «مين خد فلوس الجمعية؟» (20/11)
- `kaddab/07/` — midnight thunderstorm in the canonical lobby (night grade + lightning `BOLTS`, rain in the street-door glass, thunder/rain/drip SFX, black silhouette running up the stairs as the hook). Liar = **نعناعة (3)** (first time). Answer goes at the end of case 8.
- User 20/11: wants every case to be a stronger puzzle + more suspense/mystery + deeper animation/acting. «م.م» (daily_e14) published 19/11.
- Liars so far: c2 شطة, c3 بندق, c4 زلطة, c5 توتة, c6 عزيزة, c7 نعناعة.
- kaddab_e07 SCHEDULED by user 20/11 20:00 Kuwait, all platforms.

## يوميات «الشامبو اللي مابيخلصش» (daily_e15, 20/11 23:00 Kuwait slot)
- `daily/15/` — viral endless-shampoo prank adapted (idea only). NEW location bathroom `daily/bg/bathroom.png` (docs/locations.md).
- User 20/11: daily plan = 3 videos (kaddab 20:00 + Nanaa episode AND sketch at 23:00 Kuwait). Rejected «أول مقابلة/كريم» script ("وحش") — wants sketches adapted from viral foreign/stickman comedy.
- daily_e15 fix 20/11: Z2 audio was silent (ffmpeg -ss placed AFTER -i + afade st → whole cut faded out). Always put -ss BEFORE -i when cutting with afade.
- daily_e15 SCHEDULED by user 20/11 23:00 Kuwait, all platforms.
- FB/IG reels schedule seen 20/11 (user screenshot): S1 «سر الدور السابع» E08 20/11 · E09 21/11 · E10 22/11 · 23/11: S2 trailer + S1 recap «ملخص الحكاية كلها» · shampoo 20/11.
  → S2 «سر البدروم» E01 should start 24/11 at 23:00 Kuwait (new daily slot), one per day.
- 21/11: added TRIAL mini-series «لغز زلطة» (docs/calendar.md) — 1 week, 16:00 Kuwait.
- daily_e16 «راجل البيت» SCHEDULED by user 21/11 23:00 Kuwait.

## «مين الكداب؟» القضية 8 — «خزنة نعناعة» (21/11, 20:00 Kuwait slot) — FIRST case under growth_rules
- `kaddab/08/` — canonical الصالة (dark hook → lamp on). Small safe on the left cabinet swings open EMPTY, red LED. Keypad insert: dust on every key except 1 9 5 8.
- Clue (2 steps): cake with candles «68» (2026−68 = 1958 = Nana's birth year = the code) + birthday card «كل سنة وإنتي طيبة يا طنط نعناعة» signed «بندق» (handwritten signature, user 21/11) + hazelnut doodle → Bandaq was here today but says «ما شفتش طنط نعناعة النهارده» → liar = **بندق (3)**. Tell the answer at the end of case 9.
- Growth rules applied: native vertical cameras (`v=`), phrase subtitles + yellow key word + speaker name pill, hook 3 s then «قضية 8» tag, end «الحل بكره… تابع», own cover/thumb (`python ep.py cover`), build.py item growth=True.
- Tota's case-7 answer re-generated: «والحَلّ بِتاع الفَزُّورَة» (she read «وحِلّ» with a kasra before).
- Liars so far: c2 شطة, c3 بندق, c4 زلطة, c5 توتة, c6 عزيزة, c7 نعناعة, c8 بندق.
- kaddab_e08 SCHEDULED by user 21/11 20:00 Kuwait, all platforms.

## يوميات e17 — «قوله يا بندق!» (22/11, 23:00 Kuwait) — user idea (viral «كل مرة تشغلوها خدامة»), our version
- (rev 22/11 per user: ALWAYS two-shot, Aziza reacts to every line, B3 trimmed — the take said it twice)
- `daily/17/` — red sofa in «أوضة بندق وعزيزة» (sofa code from daily/11). Bandaq defends Aziza on the phone «لا يا ماما!», she whispers «قول لها…», hearts grow; «كنت بتكلم مامتَك؟» — «لأ… مامتِك إنتي!» → hearts pop, crash zoom «أمي أنا؟!» + laugh → end card «ابعتها لجوزك».
- 7 acted takes (flow kDKugIh2K7rlyLbgKQhT, see gens.txt). Pron lessons: write «قول لها» (not قولها); «ضهرها» → read ظهرها; «أمِّك» read with damma ×3 → use «مامتك»; to a woman spell «مامْتِيكْ» to force the kasra.
- Growth rules applied (native vertical, phrase subs + name pill, hook 3 s, own cover, build.py growth=True).

## «مين الكداب؟» القضية 9 — «مين طيّر البغبغان؟» (22/11, 20:00 Kuwait)
- `kaddab/09/` — canonical الصالة (lit); parrot cage (code) hangs by the balcony door, door latch OUTSIDE. Hook: parrot on the rail squawks «يا نهار أبيض!» (Shatta's voice pitched ×1.45) and flies off.
- AUDIO clue: each suspect opens with a different exclamation (عزيزة «يا لهوي» · توتة «يا خبر» · شطة «يا نهار أبيض»), Nana says «يا مصيبتي». A parrot only repeats what it hears often → Shatta visits a lot but says «عمري ما دخلت شقة طنط نعناعة» → liar = **شطة (3)**. Tell it at the end of case 10.
- Flashback shot on «ركزوا في أول الحلقة»; case-8 answer = table insert (cake 68 → 1958 = code, Bandaq's card).
- Pron: «البغبغان» read «البغبان» → write «البَغْ بَغان»; user wanted «ما بيتفتحش» (it worked).
- Liars so far: c2 شطة, c3 بندق, c4 زلطة, c5 توتة, c6 عزيزة, c7 نعناعة, c8 بندق, c9 شطة.
- 22/11: kaddab_e09 PUBLISHED 20:00 Kuwait; daily_e17 «قوله يا بندق!» SCHEDULED 23:00 Kuwait (user).

## 23/11 — S2 E01 re-cut under growth rules 29–32 (user: «طبق باقي اللي اتطلب» — NO splitting into parts)
- `s2/vnative.py` (new, reusable for E02–E10): native vertical = 9:16 window cut from the SUPERSAMPLED scene around the speaker (`Follow` smoothing), phrase subtitles auto-chunked (`chunk_times`) + speaker pill, hook title 3 s only, `spotlight()` lifts the bg around the characters on lit sets (rule 32), vertical cards (`v_card` in ep1.py).
- `s2e1/ep1.py` patched: frame() keeps the SS composite in `VSTATE`, endcard = ONE ask («مين اللي ماشي في البدروم؟ اكتبوا توقعكم», subscribe line removed). build.py: nanaa_s2_e01 growth=True + cta/bait.
- NEXT: same patch for s2e2..s2e10 before each airs (E02 airs 25/11).
- REV 23/11 (user's 4 fixes): «حل القضية السابقة» = separate 6.4 s opening (`s2e1/pre.py`, Tota's A02 moved there, Fahmy ✓); live-scene green bar removed; A11 + «لغز النهارده» box removed (ONE ask = end card «مين اللي ماشي في البدروم؟»); build.py next_line() has NO clock time; delivered as «… - نسخة معدلة.mp4» (148.7 s, 1080×1920), originals kept.

## «مين الكداب؟» القضية 10 — «مين سرق كاس زلطة؟» (23/11, 20:00 Kuwait)
- `kaddab/10/` (script.md, gens.txt, ep.py). Separate opening «حل القضية السابقة» (parrot → Shatta), silent clue hook, badges ① بندق ② شطة ③ عزيزة, ONE ask. Answer = **عزيزة (3)** (TV dark 9:00–9:30 + her earring). Tell it at the START of case 11 (separate opening, per rules 28/31 as now practised).
- engine: Aziza's hoops now have a red bead; `AZIZA_EARS` global lets an episode drop one ear.
- Liars: c2 شطة, c3 بندق, c4 زلطة, c5 توتة, c6 عزيزة, c7 نعناعة, c8 بندق, c9 شطة, c10 عزيزة.
- `daily/18/` «فاكر النهارده إيه؟» (23/11, 34.7 s) — red sofa two-shot. Aziza «فاكر النهارده إيه؟» → 3 wrong guesses (thought bubbles: cake / rings / market; red ✗ + buzzer, louder each time), slipper comes out, «آخر يوم ماما قاعدة عندنا» → he bounces with confetti «أحلى يوم في السنة!» → «بنـدق!!» crash zoom + laugh SOUND → ONE-ask end card «تابع بندق وعزيزة… الحلقة الجاية فيها الحماة». AZ2 take said «لأ!» twice → trimmed to the first (raw takes in audio/raw/). Delivered yt + tt + cover + yt thumb + captions; for 23/11 23:00 Kuwait (user schedules). Promise: next daily has the mother-in-law.
- 23/11: kaddab_e10 SCHEDULED 20:00 Kuwait + daily_e18 SCHEDULED 23:00 Kuwait (user). Next: S2E01 «نسخة معدلة» 24/11 23:00 (user to schedule); next daily must feature the mother-in-law (promised on e18 end card).

## «مين الكداب؟» القضية 11 — «كشكول رشدي» (24/11, 20:00 Kuwait)
- User rejected «مين أكل الكنافة» («عايز حاجة فيها فكرة وذكاء وقصة»). New: Roshdy's letter (story, lore) + canonical 7th-floor flat (apt7) theft + Tota's MIRROR-SELFIE alibi (photo insert: sun in the window + mirrored clock = 3:15, not 8:45) + green face-mask handprint. Suspects ① شطة ② توتة ③ بندق. 55.6 s.
- Nanaa cross-promo WITHOUT a 2nd ask: «من أسرار «عمارة نعناعة»» tag on the letter + caption line (S2 premiere tonight 23:00). End card = ONE ask.
- Pronunciation: «حَلّ» read حِل → voice says «إجابة القضية اللي فاتت» (title card keeps «حل القضية السابقة»); «طِلِع» read طلّع → «مين اللي كان فوق في الدور السابع». Engine: new held "sandwich".
- ANSWER (start of case 12): **توتة (2)** — selfie taken in daylight + reversed clock (lie); green clay handprint (theft). Motive: wanted to solve the building's secret first.
- REV 24/11 (user's targeted fixes, «نسخة معدلة», originals kept, NOT rescheduled): (1) photo clock was a mirrored 3:15 (hands pointed LEFT) → now a normal 8:45 rendered then the COMPLETE clock mirrored (minute hand red/long → mirrored 9 on the RIGHT; hour hand black/thick just below it — at 8:45 it sits between 8 and 9); flip-back check = normal 8:45 (`kaddab/11/check_clock.png`). Answer wording updated: the clock is honest, the SUN shows it was 8:45 in the MORNING. (2) 7th-floor shot 11.6–18.1 s lifted (moonlit base ×1.05, beam ambient 70, lighter sleeve, bigger notebook) — still night. (3) evidence photo 35.3–41.1 s: opaque (no alpha dissolve), clean cut into Bandaq (whip removed) → no double image. 55.6 s, 1080×1920, 24 fps, voices/subs untouched.
- 24/11: kaddab_e11 («نسخة معدلة») SCHEDULED 20:00 Kuwait by the user.
- 24/11: S2 trailer RE-CUT under growth rules (`promo/promo_v2.py`, wraps promo.py): native 9:16 per-segment crop (letter = blurred fill), title first 3 s only, phrase subs + speaker pill (Roshdy pill added), vertical-native news strip / CCTV HUD / «الإرسال اتقطع» / title card; end card ONE ask «الحلقة الأولى الليلة! • تابعنا عشان ما تفوتكش» (no «قريباً»). Delivered «… - نسخة جديدة.mp4» (yt + tt). Suggested slot 24/11 21:30 Kuwait (before S2E01 23:00). S2E01 SCHEDULED 23:00 by the user.
- 24/11: S2 trailer (نسخة جديدة) SCHEDULED 22:00 Kuwait by the user.
- 24/11: user postponed the mother-in-law sketch («الحماة رجعت!») to 25/11 23:00 (script drafted in chat, needs new character + designed voice, user picks 1 of 3).
- 25/11: user's study pack saved → `docs/research/studied_scripts_pack_2026-11-25.md` (Krombo S1/S2/specials, Bright Side, 7-Second Riddles summaries + URLs + transferable mechanisms; withdrawn drafts: case-12 «فانوس بندق» (Fahmy vs S2 arc, unseen-geometry clue, elimination tell), «حصالة الأسانسير» (no elevator), v1/A/B/C). Case 12 story still open. kaddab/11/script.md got a verified correction header.

## «مين الكداب؟» القضية 12 — «الجواب المختوم» (25/11, 20:00 Kuwait) — FIRST case in the NEW structure (rules 35–37)
- Hook first (hand pulls a red-wax-sealed letter from Nana's mailbox) → «الساعة ٥» doorman posts it, Sawsan films it live (phone inset) then «النت فصل» (inset: no internet / video not published) → «الساعة ٦» Nana finds the box empty → Zalata walks in «من الدرس من تلاتة» → slip «جواب مختوم بالشمع» → Sawsan / doorman → badges ① سوسن ② البواب ③ زلطة → «حل القضية 11» (green segment, case-11 visuals regenerated from kaddab/11 code: Tota, selfie with sun+clock circled, green print + mask inset) → final card «قضية 12 — مين الكداب؟» with Q0 voiced ON the card. 68.8 s (over the 45–55 target; user approved the takes as is).
- Voices flow 5UqLOziGJXsJysBIjOpG; SW1 re-take («للحاجة» read as حاجة=thing → full tashkeel «لِلْحَاجَّة»); S0 says «إجابة» (not «حل»).
- ANSWER (start of case 13): **زلطة (3)** — knew «مختوم بالشمع» though Nana only said «جواب»; at the lesson since 3, letter came at 5, Sawsan's video never went online. Sawsan + doorman know it legitimately (shown).
- 25/11: kaddab_e12 SCHEDULED 20:00 Kuwait by the user (scheduled time only; actual post time unverified).
- 25/11: **S2E02 re-cut under growth rules** (`s2e2/ep2.py`; original kept as `ep2_orig_backup.py`): native vertical via s2/vnative (SS composite graded like the 16:9, speaker-follow crop), phrase subtitles + name pill («(لاسلكي)» dropped in vertical; tape → رشدي pill), series title only first 3 s; C06 audio trimmed (no «لغز امبارح:» — revised E1 has no lock puzzle), hud «اللي غيّر القفل: البواب نفسه! ✓», C17 puzzle removed (PUZ=1e9), endcard ONE ask «مين صاحب العربية السودا؟ اكتبوا توقعكم» (subscribe line removed). 148.4 s. For 25/11 23:00 Kuwait (user schedules).

## «مين الكداب؟» القضية 14 — «الطرد على الدكة» (27/11) — ✅ جاهزة، مستنية جدولة إسلام
- Script = Instinct draft + Eslam's edits (17:29); voices approved 17:41 (flow ZJ3ksFXWGYOixzy3hgSd, one take each — `kaddab/14/gens.txt`).
- `kaddab/14/ep.py` (57.2 s): CCTV hook (parcel on the bench 06:09→06:12, glitch → 06:15 empty) → Nana down the stairs → Zalata + Tota → Tota replays «كاميرا المدخل» → suspects arrive (stairs / street door) → each statement as a sepia flashback «حسب كلامه» (stairs shots keep the bench off frame) → «حل القضية ١٣» from clean case-13 frames (`grab13.py` → `c13/`) → final card ① شطة ② سوسن ③ البواب.
- Delivered: `delivery/yt|tt/مين الكداب - القضية 14 - الطرد على الدكة*.mp4`, `publish/thumbs/kaddab_e14_cover.jpg|_yt.jpg`, `publish/captions/kaddab_e14.html`.
- FINAL = «نسخة ب» (54.8 s): T2 without the Aziza sentence («قال خاتم… وهو فوق على السطوح…») — Eslam 19:45 «معتمد الصوت كمل».
- ANSWER (opens case 15): ② سوسن — camera shows the parcel until 06:12; she said empty at 06:11.

## «مين الكداب؟» القضية 13 — «علبة عزيزة» — action-continuity cut (26/11)
- Handoff from social-hub `handoff/case13/` copied to `kaddab/13/`; new `kaddab/13/ep.py` (old static `ep13.py` kept). Approved v2 voices sliced per manifest into audio/L1..L15 (lines intact; only the gaps re-timed). Canonical places used instead of the generated room.jpg/close.jpg: bandaq_room (room under the stairs → exit by the room door, no stairs), s1e10 lobby (bench + Sawsan filming), s2e6 roof; the box/side table/dough table/ball/sesame drawn by code (same box in wide + close-ups). Engine: new held "ring".
- Action: lid flips open (hook) → kneading → ring into the box (CU) → lid shut → walk out of the door → enter the lobby from the same side → past the doorman → out of the street door → Shatta on the roof (sesame CU) → «الساعة ١٢ ونص» back in → lid opens → empty → 2 sesame seeds on the lid → everyone walks in → ① سوسن ② البواب ③ توتة ④ شطة → «حل القضية ١٢» → card. 83.9 s. Vertical subs at y 560 (wall, above heads). speaker_check.jpg = per-line contact sheet.
- Outputs uploaded to social-hub `handoff/case13-final/` (user request). ANSWER (case 14): شطة ④.
- 27/11: daily_e19 «اللمبة» (Bandaq & Aziza, user script) DELIVERED — 39.2 s, canonical bandaq_room at night + new code props (ceiling bulb, wall switch); voices flow 4MfPdSPduYYc4JxrVPSU (daily/19/gens.txt). Pronunciation: «بندق» still misread in v4 → line uses «يا راجل»; «قابضاها»→«واخداها»; «تقعد»→«فضلت»; «مَلّى»→«مَلا»; «بتشتغل/بتنوّر من غير شعر»→«ومش محتاجة قصايد» (user-approved). Waiting for the user to schedule (23:00 slot).
- 27/11: 3D look tests (new_look_plan) — Shatta Mixamo+v3-face merge works; camera-match test (perspective cam from rug VP (917.5,292.8), est. focal 1934 px) in /tmp/cm (not in repo); Zalata Mixamo body test started (no face merge yet, per user).

## 29/11 22:05 — S2E07 «فهمي التايب» re-cut under growth rules (owner: «رندر … بالشكل الجديد»)
- `s2e7/ep7.py` patched like E6 (original kept as `ep7_orig_backup.py`): native vertical via s2/vnative (SS composite for lit sets; torch/eyes/spark/dark shots cropped from the finished 16:9 grade), follow the speaker only while he is in the shot, else actors' centre, insert/scan/POV shots keep the director's framing; title only first 3 s; phrase subs + name pill; J12 mid vote + J13 follow line + phone insert removed; endcard = ONE ask (vote صادق/كداب). Existing audio only. 124.0 s.
- Delivered «عمارة نعناعة - الحلقة 7 - فهمي التايب - نسخة جديدة.mp4» (yt 45 MB + tt 1080×1920 26 MB). Not scheduled by me.

## «مين الكداب؟» القضية 17 — «جرس الساعة ٣» (29/11 for 30/11 20:00) — FIRST case in the NEW format (owner 22:40)
- Owner: no «مين الكداب» any more → an event happens → investigation → the detective says «أنا عرفت مين اللي عمل كده» → «لو عرفت اكتب في التعليقات». Answer NOT said; opens the next case.
- `kaddab/17/` (SCRIPT.md, gens.txt, ep.py, grab16.py → c16/ clean case-16 frames for «حل القضية ١٦: البواب»). Canonical stairwell (night/evening grade). Code: door leaf, bell button, red kite string, flour, paw dots, cat «مشمش» with bell collar, chair, kite+spool, clock insert 3:00.
- Voices flow yu1SONrWZy9Mzv4tHsJz, one take each; B1 = owner's colloquial pick «هدّيله بالمغرفة ع قفاه»; Z4 v3 «وفيه خيط مربوط في الجرس… وآخره متاكل!» (v1 خيط/معضوض & v2 فتلة/متقرضة rejected as فصحى/مش حلوة).
- ANSWER (opens case 18): the cat مشمش (jingle before each ring, paw dots, Shatta's forgotten kite string → pulls the bell).
- Delivered `delivery/yt|tt/مين الكداب - القضية 17 - جرس الساعة 3.mp4` (71.3 s), covers kaddab_e17_*, caption md in kaddab/17.

## 01/12 12:10 — S2E08 «ليلة البدروم» re-cut under growth rules (owner: «رندر الحلقة اللي عليها الدور»)
- `s2e8/ep8.py` patched like E6/E7 (original kept as `ep8_orig_backup.py`): native vertical via s2/vnative (SS composite graded with the same light map → torch/dawn beam kept), follow the speaker only while he is in the shot (the duplicate Abdo entry handled), time-lapse/scan shots centred; tiles insert shown whole in 9:16 (fit + «أنهي بلاطة؟»); title only first 3 s; phrase subs + name pill; K20 mid-video puzzle + K21 follow line + phone insert removed (tiles insert kept 2.6 s, silent); endcard = ONE ask «الكنز كان تحت أنهي بلاطة؟» with 4 option buttons (النجمة/الوردة/الهلال/السادة). Existing audio only. 119.3 s.
- Delivered «عمارة نعناعة - الحلقة 8 - ليلة البدروم - نسخة جديدة.mp4» (yt 1920×1080 + tt 1080×1920). Not scheduled by me.
