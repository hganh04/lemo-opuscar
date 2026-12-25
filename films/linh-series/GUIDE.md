# Linh đi thực tập: how an episode is made

A vertical cartoon series about legal English for Vietnamese law students. 1080×1920, 24 fps, about two minutes, everything drawn in code in the style `styles/scifi-toon/STYLE.md`. This guide is for whoever makes the next episode. It replaces nothing in `AGENTS.md` / `DIRECTOR.md`; it adds what the series has settled.

## 1. What every episode must have

1. **Hook in the first second**: a picture that needs an explanation, a line under two seconds. Then "x giờ/ngày trước".
2. **One English legal term**, guessed wrong by Linh at the end of the previous episode. The story is the wrong guess taken seriously, then turned over by the right meaning.
3. **A deeper script than the last one, with several real shocks**: a clue shown in plain sight, a reversal about every 20 seconds, one reversal of who the villain is, and a feeling under the joke. A second viewing must show something new.
4. **A quiz in the middle** (three answers, five seconds, "bình luận đáp án"), then the rule with its Vietnamese counterpart (article number on screen) for a few seconds.
5. **Real camera work**, each move with a reason: dolly zoom, split diopter, match cut, one-take, whip, orbit, bullet time, rack focus, low wide, snorricam, silhouettes. Never the same signature shot as an earlier episode.
6. **Acting before talking**: anticipation, action, overshoot, settle; eyes lead, head follows, body last.
7. **New music and new sound effects, in a style that is current**, never one used before (table below).
8. **The end**: the next English term, Linh's confident wrong guess, narrator: "Đúng hay sai? Hẹn bạn ở tập sau!", a card "XEM Ở TẬP n NHÉ!", and a last image worth a comment.

Vietnamese lines in Vietnamese voices, English terms in English pronunciation. No school logo on the shirts. No library credit or watermark in the films. Never repeat a term:

| Tập | Term | World | Music |
|---|---|---|---|
| 1 | Execute | office | – |
| 2 | Time is of the essence | office | – |
| 3 | Without prejudice | DUE students | – |
| 4 | Consideration | lecture hall, five imagined worlds | – |
| 5 | Act of God | Linh sues the Sky; Heaven | lion-dance drums, đàn tranh, trap, 144 |
| 6 | Jointly and severally | corridor horror, cliff, night roof, vault | drift phonk, western, music box |
| 7 | Power of attorney | a second Linh, clock tower, falling set | synthwave, crooked waltz |
| 8 | Liquidated damages | time loop at Vy's office, a machine that takes cups, a sea of milk tea | Jersey club 140, office bell, felt piano |
| 9 | Quiet enjoyment (Linh: "hưởng thụ trong im lặng ạ?") | to be made | new |
| 10 | Grace period (Linh: "thời kỳ duyên dáng ạ?") | Tết special | new |

## 2. The cast

- **Linh**: law student at DUE, sure of herself, always guesses from the dictionary. Black bob. Since episode 7 she reads before she signs, and Vy has offered her an internship.
- **Khoa**: tall quiff, milk-tea stain on his polo, brave for four seconds. **Minh**: curls, round glasses, finds things.
- **Thầy**: tall, thin, moustache, tie and vest, honeycomb slippers, always a milk tea. Never raises his voice; usually behind it all, always teaching.
- **Luật sư Vy**: white suit, red heels, ponytail. Frightening in 6, unmasked in 7: ten years ago she also signed without reading. Now Linh's mentor.
- **Anh shipper**: orange helmet, cheerful, delivers the bad news. **Người dẫn**: narrator.
- Voices are in `cast/` (synthetic, designed from text). Keep them; design new ones for new people with `tools/design_cast.py`.

## 3. Starting

Copy `films/linh-attorney` to `films/linh-<term>` without `out/`, `voice/`, `events.json`, `poster.jpg`, `subtitles_vi.srt`, `CREDITS`, and take the newest `engine/` from `films/linh-series/engine` once `films/linh-series/engine/RIG.md` exists (character rig 2: arms and legs with bones, bodies that face where they go, a straw that reaches the lips). **Do not animate people on the old rig**: hands and faces came out bent. Until rig 2 is there, write, record, compose and build sets. `git fetch origin claude/gracious-davinci-18ec9a` shows whether it has landed.

`films/` is ignored by git: `git add -f`, without `out/` and without mp4 files.

Files of a film: `story.js` (one timeline: shots, lines, pauses), `lines.json`, `picks.json` (takes used), `main.js` (one function per shot, captions, sound events), `engine/`, `audio/` (`score.py`, `foley.py`, `mix.py`, `mix.json`), `tools/`, `TREATMENT.md`, `FACTS.md`.

| Step | Command |
|---|---|
| Once per machine | `sh plugin/skills/lemo-opuscar/scripts/setup.sh deps music`, `npm i` if needed, then `films/linh-series/tools/setup.sh` in the background (10–20 min, 16 GB) |
| Sound library | clone `hganh04/stickman-video-director` (attach it with read access) and set `SFXLIB=<clone>/skills/directing-stickman-videos/assets/b-audio-library`. Without it, use the `sfx/` folders of episodes 5–7 and synthesis. Keep to CC0 sounds |
| Record | `. films/linh-series/tools/env.sh; cd films/X/tools; $TTSPY takes.py --seeds 1` (about 20 s a line; one process only, two run out of memory) |
| Hear | `$TTSPY $T/hear.py $WORK/tts/wm out/takes/*.wav`: retake what comes back wrong with other seeds, or reword it. Lines under three syllables come out garbled: add words. English terms: a part `"en3:Term"` says it three times; pick with `"id-1#1"` |
| Voice | `$T/prov.py <film dir>` → `out/prov.json` → `picks.json`; `tools/voice.py`; delete `voice/words.json`, then `$TTSPY tools/words.py $WORK/tts/wm` |
| Look | `$T/shots.sh X .55 a.jpg`, `W=300 $T/strip.sh X b.jpg shot:0:2:.083` |
| Text | `node $T/read.mjs films/X .125 4` (reading time) |
| Build | `$T/make.sh X` in the background, about 5 min |
| Hear the mix | `$TTSPY $T/mixhear.py $WORK/tts/wm out/mix.wav 0 60` |

Never record and render at the same time. Voice at least 7 dB over the music; no big hit on the key word of a line. −14 LUFS.

## 4. Motion and direction: check this on every shot, at one drawing per step

Viewers notice a broken body before anything else. For every shot, step through at 1/12 s and look at each person:

1. **Bones**: upper arm, forearm, thigh and shin keep their length. Elbows and knees bend one way only. Nothing curves like a noodle, no hand grows out of a sleeve, no arm crosses the face unless it means to.
2. **One direction**: feet, knees, hips, chest, arms and face agree. Somebody who walks left has feet, knees and nose pointing left. A turn starts with the eyes and passes down to the feet.
3. **Faces**: both corners of the mouth level unless it is a smirk; four clean mouth shapes; features stay inside the outline; a face in profile is drawn as a profile (nose, then lips that stand out from the edge, then chin).
4. **Contact**: a straw ends between the lips, a pen on the line, a hand on the handle, feet on the floor, fists on the wood. Weight goes down before it goes up.
5. **Depth**: nobody stands inside a wall, a table or another person. Long walls are cut into pieces so that they sort properly.
6. **Hands** in front of the chest or beside the body when they do nothing; they move from pose to pose and rest there, never on a sine wave.
7. **Smoothness**: no limb jumps between two drawings unless there is a cut or a smear.
8. **Composition**: heads are not cut by the frame, nobody hides behind a subtitle or somebody's back, the subject is large enough for a phone.

## 5. Law

Check every claim. Vietnamese law sites may be blocked: use search results, cite the article number, keep sources in `FACTS.md`, and tell the owner that a lawyer should compare with the official text. Simplify, but never teach a false rule; put the exceptions in `FACTS.md`.

## 6. Delivering

Watch the finished file frame by frame (contact sheet, no black frames, length, −14 LUFS), then send the mp4, the subtitles and a poster made from the strongest frame. Commit the sources to your own branch and push. Report in Vietnamese, briefly: what to check by ear, which articles to verify, which credit line must be pasted (anything that is not CC0).
