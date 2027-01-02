# Linh đi thực tập: how an episode is made

A vertical cartoon series about legal English for Vietnamese law students. 1080×1920, 24 fps, about two minutes, everything drawn in code in the style `styles/scifi-toon/STYLE.md`. This guide is for whoever makes the next episode. It replaces nothing in `AGENTS.md` / `DIRECTOR.md`; it adds what the series has settled. A new account, machine or session starts with [`BAN-GIAO.md`](BAN-GIAO.md); what the owner wants and has complained of is in [`YEU-CAU.md`](YEU-CAU.md).

## 1. What every episode must have

1. **Hook in the first second**: a picture that needs an explanation, a line under two seconds. Then "x giờ/ngày trước".
2. **One English legal term**, guessed wrong by Linh at the end of the previous episode. The story is the wrong guess taken seriously, then turned over by the right meaning.
3. **A deeper script than the last one, with several real shocks**: a clue shown in plain sight, a reversal about every 20 seconds, one reversal of who the villain is, and a feeling under the joke. A second viewing must show something new.
4. **A quiz in the middle** (three answers, five seconds, "bình luận đáp án"), then the rule with its Vietnamese counterpart (article number on screen) for a few seconds.
5. **Real camera work**, each move with a reason: dolly zoom, split diopter, match cut, one-take, whip, orbit, bullet time, rack focus, low wide, snorricam, silhouettes. Never the same signature shot as an earlier episode.
6. **Acting before talking**: anticipation, action, overshoot, settle; eyes lead, head follows, body last.
7. **New music and new sound effects, in a style that is current**, never one used before (table below).
8. **The end**: the next English term, Linh's confident wrong guess, narrator: "Đúng hay sai? Hẹn bạn ở tập sau!", a card "XEM Ở TẬP n NHÉ!", and a last image worth a comment.

**From episode 15 on (the season "Đồng bào", `films/linh-que`, 2 January 2027).** The owner refused the first version of 15 to 20, a parody of a famous film each (`films/linh-phim`, kept in git, not to be posted or copied): "không thích hợp khi sử dụng các ref các phim", "loãng nội dung", "không thể níu kéo được người xem và rời xa khỏi nội dung của 15 tập đầu", "mất luôn cả đoạn giới thiệu tập mấy". What holds now:

- **No plot borrowed from a film.** Jokes and pictures come from how Vietnamese people live: a father who only asks "ăn cơm chưa", a mother who "likes" the fish's head, the boy who stayed in second grade for three years, "mười điểm, không có nhưng". At the centre one love: father (15), friends (16), mother (17), teacher (18), the alley (19), the country (20).
- **The way of telling of episodes 1 to 14**: a picture that needs an answer → the title plate with number and term, read aloud (`Q.tenTap`, line `n0`) → "… trước" → the wrong guess → the quiz with five seconds → the right meaning with its article → the turn → a question to the viewer → the next wrong guess → the duck. Two and a half to three minutes, under 180 seconds.
- **The wrong guess has to do something in the story.** In 16 it saves Minh's life, in 17 the fish is the clue, in 20 it is right for the first time.
- **The term is the key of the turn**, not a lesson put in between: "bỏ hết, còn đúng một ý" (15), "đâu có ai cấm em trả" (18), "hợp đồng hết rồi, mà điều này vẫn còn sống" (19).
- Flag, hundred eggs, Giỗ Tổ: drawn plainly, nobody jokes on them, nothing lies over them. No map. Nothing military.
- Nothing that must be read below y 1600 (TikTok writes there); a telephone that fills the picture ends above the subtitle (`Q.dienThoai(540, 905, .9, …)`).
- Tools, in order (`linh-que/tools`): `lines.py` → `takes.py` (recording) → `hear.py` → `english15.py`, `put15.py` (English terms) → `prov.py`, `chon.py` (which take) → `voice.py` → `words.py` → `am.sh tNN` (events, score, mix, subtitles, credits) → `soi.sh tNN out.jpg .2,.5,.8` (contact sheet, prints every page error) → `linh-series/tools/queue.sh linh-que/tNN` → `bia.sh`, `loi.py`. What the films import: `engine/que.js`; the people of the season: `engine/cast20.js` (test sheet `test20.html`); the music: `linh-que/audio/que.py`, one melody ("khúc quê") that every episode comes home to on its own instrument.
- **Recording alone on its cores.** Any other job with threads makes the voice model ten to thirty times slower. `OMP_NUM_THREADS=3 OMP_WAIT_POLICY=PASSIVE taskset -c 0-2` for the recording and `taskset -c 3` for everything else lets both run.

**The first version of 15 to 20 (the film season, `films/linh-phim`, 29 December 2026): replaced, no longer the model. Its notes on movement, subtitles and sound still hold.** The owner's first posts got about 2,000 views on TikTok; the script had to hold people who have never seen the series. What changed against the list above, and stays changed unless the numbers say otherwise:

- 85 to 115 seconds, a cut about every three seconds, no quiz that stands still. The right meaning of the term is the key that solves the story, shown for the four seconds in which it solves it.
- The first frame is a shot everybody knows from a famous film, with Linh in the wrong place in it, and one line under three seconds. Before second ten: what she needs, by when, what she loses.
- **The title comes right after the opening scene** (the owner missed it in the first cut of 15 to 20: "không có nói tập mình tập mấy luôn"): a shot `title` of three to four seconds with `A.tenTap(t, s, n, 'TERM')` over a picture in the manner of the film it parodies, and the narrator says "Linh đi thực tập! Tập …! <term>" (line `n0`). Never leave it out to save seconds.
- **A movement is drawn the way a body does it, with the bones of our cast.** Two versions of the crawl in 16 were refused: two figures that slid along with their chins in their hands, then one traced from a clip of a man with a man's long limbs ("dị hợm"). What stayed: `engine/truon.js`, the rhythm of the clip on the short arms and legs of Linh and Khoa, the face looking where they go, an elbow that stays put on the floor while the body comes over it.
- **Nothing military**, in words, jokes or pictures (the owner, 29 December 2026).
- Every film stands alone; the thread (one lawsuit, each verdict causing the next trouble) is a reward for those who follow. Planted: the narrator is thirsty at the end of 15 to 18, the Boss's stick is a microphone, his voice is the narrator's, lowered; 19 cuts the narrator off; 20 has none until the mask falls.
- A parody takes a film's situation, camera move and light, never its picture, tune, costume or logo. Plan, rules and plants: `linh-phim/TREATMENT.md`. Its own tools (`linh-phim/tools`): `lines.py` (every line of the season) → `takes.py`, `hear.py` → `english15.py`, `put15.py` (the English terms) → `picks.sh` (which take is in the film, builds `voice/`) → `words.py` → `am.sh tNN …` (events, score, mix, subtitles, credits in one go) → `linh-series/tools/queue.sh linh-phim/tNN` → `bia.sh` (covers), `loi.py` (posting texts).
- **Nothing that must be read below y 1600.** TikTok writes the name, the text and the music of the post over the lowest 300 pixels, so `A.tikTok()` keeps every subtitle above it, and what a subtitle would hide (a duck's tag, a stamp, a print) moves up. `linh-series/tools/dung.mjs <film>` lists where a subtitle lies on a card or on the shirt's print; props drawn without a text box still need eyes on the contact sheet.
- The voice over the music: `audio/mix.py` lowers music and effects under every line until it stands 9.5 dB and 7 dB above them. `clear` in `mix.json` asks more for one line (the title: 15 and 15). New people: `engine/cast15.js`; what the season's films import: `engine/phim.js`; the lines of all six: `linh-phim/tools/lines.py`.

Vietnamese lines in Vietnamese voices, English terms in English pronunciation. No library credit or watermark in the films. Never repeat a term:

| Tập | Term | World | Music |
|---|---|---|---|
| 1 | Execute | a law office, a scaffold in her head, ten thousand ducks | electro swing 128 |
| 2 | Without prejudice | a paper battlefield: the letter without his shield | UK garage 132, harpsichord, war drums |
| 3 | Time is of the essence | an empty finish line, a perfume commercial, a children's ward | afrobeats 104, kalimba |
| 4 | Consideration | lecture hall, five imagined worlds; the course is Luật Thương mại 2 | dembow 96, clarinet and marimba, a king's brass, harpsichord |
| 5 | Act of God | Linh sues the Sky; Heaven | lion-dance drums, đàn tranh, trap, 144 |
| 6 | Jointly and severally | corridor horror, cliff, night roof, vault | drift phonk, western, music box |
| 7 | Power of attorney | a second Linh, clock tower, falling set | synthwave, crooked waltz |
| 8 | Liquidated damages | a time loop of late minutes, a wall of milk tea | Jersey club, felt piano |
| 9 | Quiet enjoyment | a haunted room for rent; Yên, the ghost with a lease | the room's own noises, vinahouse |
| 10 | Grace period | Tết: no 30th this year, home at 00:49 | light vinahouse, đàn tranh, monochord |
| 11 | Golden parachute | Mùng Một Tết cha: the sacked director, Dad's paper | amapiano, moon lute, nylon guitar |
| 12 | Blind trust | Mùng Hai Tết mẹ: the heist of a biscuit tin | drum and bass, toy piano |
| 13 | Silent partner | Mùng Ba Tết thầy: the whole film seen through Yên's eyes; 31 "em" | nu-disco Tết 118, đàn tranh, upright, đàn bầu |
| 14 | Cooling-off period | why Yên became a ghost: the bicycle, seven days in two halves of the picture, the flood, the red basin, the letter nobody could deliver | one melody at 124: ballad at half time (62), ice, melodic techno |
| 15 | Skeleton argument | the father's X-ray between the banana leaves; a skeleton who pleads for him | bossa 96, nylon guitar, xylophone as bones, harmonica |
| 16 | Under duress | Minh in room 9 before a video call; a paper wall that falls | trip-hop 84, electric piano, telephone; chase 168 |
| 17 | Red herring | three women who say "I am her mother"; the house of dì Năm, the fish's head | detective bolero 100, accordion, pizzicato; then đàn bầu and strings |
| 18 | Time-barred | an old schoolyard; a teacher calls the roll to an empty class | piano waltz 84 with a ticking watch; horns, side drum |
| 19 | Survival clause | an alley, seven doors, a paper with thirty thumbprints | lo-fi 82, bamboo flute; bamboo drums 120 |
| 20 | Class action | a fishing village that lost its name; a hundred windows; the table of Giỗ Tổ | big drum, đàn tranh, strings 96; vinahouse 130 |

Short episodes have also used: Invitation to treat, Frustration, Default, Third party, Remedy, Fair wear and tear, Good faith, Non-disclosure agreement (23 tháng Chạp, ska 152), Resolution (New Year's Day, side film of episode 2, `linh-dau/t21`: festival pop 128 round "Auld Lang Syne"; midnight goes round the world and every clock has its hands up).

**Episodes 1–3 were made again** on 2026-12-25 in `films/linh-dau` (`t1`, `t2`, `t3`, and since 2026-12-26 `t4`, which replaces `films/linh-consideration`; shared `engine/`, `audio/`, `tools/`, `cast/`, like the short episodes in `films/linh-ngan`). They plant what later episodes harvest: the guard with honeycomb slippers is Thầy (he turns round at the end of 3); the other side's lawyer in 2, never shown whole, is Vy; the duck with an intern's badge. The versions made with explainer-video are replaced.

**One engine for every episode** (since 26 December 2026): `films/linh-series/engine`. It holds rig 3 and everything the episodes had added to their own copies (all the people, sets and props of episodes 1 to 13 and the short ones). Change it there, never in an episode's own `engine/`, then run `films/linh-series/tools/sync.sh [episode …]`, which copies it into the episodes. A new episode starts from this folder. The owner's notes of 25 December (arms that came apart at the shoulder and the wrist, unfinished hands, things held by nobody) were worked through in all twenty films that night: `TIENDO.md` lists what was wrong in each, and is the list to check a new episode against.

**The duck signs every film** (since 26 December 2026, the owner's wish: it is the signature of the series, and its tag changes with the film). One line in `main.js`, before `K.roll(` / `go(`: `vitKy({ tag: 'CON NỢ\\nSỐ 5', x: 760, y: 1700, pose: { sad: 1 } })` (`engine/sign.js`, all options are at its top). It hops in two seconds before the end, quacks (`vitQuac`) and stays. The tag: one or two short lines, a joke on this film's term or last picture, never one used before:

| Tập | Tag | Tập | Tag |
|---|---|---|---|
| 1 | ĐÃ KÝ TÊN | 11 | NGHỈ VIỆC CÓ LƯƠNG (falls in: `drop`) |
| 2 | BỊ CÁO THA RỒI | 12 | NHẮM MẮT TIN LUÔN |
| 3 | BẢO VỆ MỚI | 13 | GÓP VỐN IM RU |
| 4 | CÓ QUA CÓ LẠI | Invitation to treat | UỐNG LY 13 |
| 5 | KIỆN ÔNG TRỜI | Frustration | CŨNG ĐANG BỰC |
| 6 | CON NỢ SỐ 5 | Default | VỊT MẶC ĐỊNH |
| 7 | VỊT ỦY QUYỀN (swims: `swim`) | Third party | BÊN THỨ BA |
| 8 | TRỄ LÀ PHẠT | Remedy | KÊ ĐƠN: QUẠC |
| 9 | CẤM QUẠC | Fair wear and tear | MÒN TỰ NHIÊN |
| 10 | XIN THÊM 1 NGÀY | Good faith | VỊT THẬT LÒNG |
| 14 | CÒN TRONG HẠN (swims: `swim`) | 23 tháng Chạp | KÍN MỎ |
| 15 | CÒN ĐÚNG 1 Ý | Resolution (Tết dương) | MAI BẮT ĐẦU |
| 16 | MẬT KHẨU: QUẠC | 17 | CŨNG THÍCH ĐẦU CÁ |
| 18 | TRỄ 14 NĂM | 19 | THỨ TÁM LÀ VỊT |
| 20 | CÓ MẶT | | |

Used in the first version of 15 to 20 (`linh-phim`), not to be used again: CÒN 3 KHÚC XƯƠNG, HẾT LÀM MÈO, CON THỨ TÁM, HẾT HẠN LÀ HẾT, SỐ 000, VÔ CỰC QUẠC.

Used in the middle of a film, not to be used again: DJ VỊT (3, at a record player; `deck` in `linh-dau/t3/caphe.js`).

Keep it off the captions (they are drawn over it), faces and the last card. In 1 to 4 the duck was in the last shot already: only its tag is new (`vit(…, { tag })`).

**English terms** are recorded by a voice described as native American, then given the character's own voice: `films/linh-dau/tools/english.py`, `putenglish.py`, `timbre.py` (OpenVoice V2 converter, MIT). If a reading sits more than two semitones above the character, bring it down (`PITCH`). Then run `tools/twice.py <film dir>`: two readings less than .2 s apart come through as one, and episode 1 said "execute the agreement" twice; a speech recogniser does not notice. The other way round happens too: a short first word with a stop inside ("Act" of "Act of God") is cut off when the take is split into utterances; episode 5 said "of God" twice until the owner heard it. Let the recogniser read every line with English in it **in English** after `voice.py`, and compare the words. An old line whose takes are gone gets a new term in front with `tools/enhead.py`.

**The crowd** (laughs, gasps, cheers, screams) is recorded from `crowd.json` with the episode's own cast and kept in the episode's `crowd/` as FLAC, in git. In the night of 26 December nine episodes were mixed again without it, because the recordings had only been in `out/`, and nobody was told: the mix stops now when they are missing. A new sound under a finished picture: `tools/resound.sh <film> <name>`. A film that uses a sound for the first time: `tools/sfxfrom.py <film>` brings the recording and its credit from another film.

**The shirts** (`engine/uniform.js`, since 26 December 2026, the owner's wish): the students have two. **Somebody wears the shirt of the Faculty of Law in every film**, short ones and new ones included (`luat`: white polo, a blue line on collar and sleeves, KHOA LUẬT on the wearer's left chest, the round emblem on the back); the shirt of the university (`cam`: orange sleeves, green cuff, blue collar) may be mixed in, as the scene suggests. One line per film, after the imports of `main.js`:

`wardrobe({ linh: 'luat', khoa: 'luat', minh: 'cam', extra: .5, in: { bus: { linh: 'cam' } } });`

`extra` is the share of the class in the faculty's shirt; `in` is another day, by shot or by world. Same day, same shirt, also from one episode to the next (4 and 5, the yard of 5 and 6, the bus of 6 and 7). Khoa's stained shirt is always the faculty's. Where everybody wears áo dài (11, 12, 13) the shirt comes in with the law: Linh in the sky in 11, in the explanation in 12, the pupils of today among the thirty-one in 13. A loose sleeve in a close-up takes its colours from `sleeveOf('linh')` (`fill`, `shade`, `cuff`, `stripe`), never from `C.orange`. `?ao=luat` or `?ao=cam` puts everybody into one shirt, to compare. Test sheet: `test.html?v=4&ao=luat` in `linh-dau`.

The print must look printed on cloth, not stuck on (the owner's note on the first version: stiff). Its letters are outlines (`engine/print.js`, made by `tools/print.py` from Montserrat, SIL OFL 1.1) that go round the chest, boil with the line, rise with a raised arm and hang between two folds. **All three lines are always drawn, at any distance** (the owner's note: strokes in the place of the small letters looked as if the name of the school had gone). Nothing may lie on it: the intern's badge, the name badge, the stethoscope, the patches, the milk-tea stain and a sheet in the hand hang or sit beside or below it, the DUE crest of episode 3 belongs to the orange shirt.

**The cut of the shirt** (27 December 2026: the owner found the first one ugly, "nhìn xấu quá", and chose proposal A of the four in `ao/4-phuong-an.jpg`: the real shirt, better sewn). Type that is narrow by design (Barlow Condensed) instead of a squeezed line; a print that ends before a hanging sleeve; a placket with an outline and blue buttons under a collar that opens; a thread where the sleeve is sewn on; a hem; one wedge of shade under the arm, no loose scratches. Test sheet: `test.html?v=9&ao=luat` (1800 × 620).

**The subtitle stays below the print** as well: `node films/linh-series/tools/seen.mjs <film>` measures every shot and says by how much to lower it (`cap` in `main.js`). The intern's badge hangs low by both corners, the name badge LINH sits under the print (`badgeAt` in `sets7.js`).

**Memes** (the owner asks for them since 27 December 2026): play the format with our own people, drawing, words and music, never the clip, the picture or the tune of the original; the characters keep their own hair; a line or a cause leads into it and the story comes back afterwards; none on the quiet scene of a film. Used so far: 1 the stopped film, the sums in the air, the jumping lens, the dancing bearers, the drink in a room that goes under (`linh-dau/t1/open.js`, `meme.js`); 8 fourteen million futures; 15 to 20 a film each (see above). Frames without captions, for a trailer: `?nocap=1`.

**A camera over flat artwork**: `Tn.BASE.m` in `toon.js` is the matrix every `reset()` starts from; set it (as `view(cx, cy, zoom, roll)` in `linh-dau/t21/nammoi.js` does) and the whole picture is drawn again at that size with lines of the same weight, instead of being enlarged. Back to `null` before the captions. Small figures get thinner lines (`thin` in `t21/main.js`), or an open mouth looks like a beard.

**A shot added to a film that is already drawn**: `tools/chen.mjs <film> <old times> <new shot> …` draws only the new shots and joins them into the old picture (two minutes instead of a whole render); the old times come from `tools/times.mjs` before the change.

**One look for every cover** (the owner, 29 December 2026: "sao 5 tập này cái ảnh bìa không giống như 15 tập đầu vậy", about a season whose covers had their own plate colours and no English term). In the season's films: `A.cover(line 1, line 2, number, TERM, { zoom, cx, cy })` in `engine/phim.js`, which is `cover.html` line for line: two lines at the top (y 190 and 325), the blue plate `#2b3f9b` at y 1690 with the number and the term in yellow. Only the four Tết episodes (10 to 13) have another plate. `linh-que/tools/bia.sh` draws them; put a new set next to the old ones (`montage`) before it is delivered.

**The TikTok cover** (3:4, `trang/bia-tiktok.json` and `tools/bia34.mjs`, see `trang/README.md`): every new film needs its line there. Its plate reads "LINH ĐI THỰC TẬP, TẬP n: TERM", the owner's wish of 29 December 2026.

**Covers**: `tools/covers.sh` draws all covers with a student's shirt again; `tools/cover.sh` draws every cover in one look over a frame of the film. **The page** the owner posts from is `trang/` (see `trang/README.md`): films, covers and texts in one place.

## 2. The cast

- **Linh**: law student at DUE, sure of herself, always guesses from the dictionary. Black bob. Since episode 7 she reads before she signs, and Vy has offered her an internship.
- **Khoa**: likes Linh; in 14 he admits that the present was his, and she had known it from the milk tea on the lid; tall quiff, milk-tea stain on his polo, brave for four seconds. **Minh**: curls, round glasses, finds things.
- **Thầy**: tall, thin, moustache, tie and vest, honeycomb slippers, always a milk tea. Never raises his voice; usually behind it all, always teaching.
- **Luật sư Vy**: white suit, red heels, ponytail. Frightening in 6, unmasked in 7: ten years ago she also signed without reading. Now Linh's mentor.
- **Anh shipper**: orange helmet, cheerful, delivers the bad news. **Người dẫn**: narrator.
- **Mẹ, Ba** (episode 10 on; `cast10.js`): Mum has no earrings since 2024, she sold them for Linh's enrolment (12). Ba, Trần Văn Hai, 30 years at May Sao Hôm (11). `young: true` for both, `ear` draws earrings.
- **Sếp Tài** (`cast11.js`): the sacked director, once Ba's apprentice; a mole beside the mouth, a gold tooth. **Bé Na** (`cast11.js`): six, the brain of the gang. **Yên** (`cast12.js`): Thầy's classmate, a ghost since 1996. In 13 she is called "cô" by thirty-one pupils, and leaves at the end of Tết; Thầy will pour two cups every year. It was she who paid his last school fee. In 14 we see how: in 1996 she sold the bicycle he had built for her; he called it greed, they were silent for seven days; on the night of the flood she went back for a child, put the letter "Mình chờ cậu ở phòng số 9" into the red basin with it, and waited there for thirty years. The child is Vy. He was ten minutes late. On 14/2/2027, the seventh day after she left, he took the sentence back, and she went for good.
- **1996** (`sets14.js`): the bicycle and who rides it (`ride`), the road and tonight's street from the side (`road96`, `street27`), the bicycle shop and its owner (`xeShop`, `CHU`), water over any 3D set (`floodOver`), the red basin and the letter (`basin`, `letter`, `envelope`), the wall of ice, one half of the picture (`halfOf`). Test sheet: `test14.html?v=0`.
- **Cóc** (episode 5; `linh-act-of-god/coc.js`, `coc()`, test sheet `test-coc.html`): the toad of the folk tale, uncle of the Sky; round, big eyes, red bow tie; says one line, laughs at whoever wants to sue the Sky. Voice `coc` in the episode's `cast/`.
- **A meme the owner sends**: take its acting (pose, motion, camera, length, rhythm of the sound), not its looks. The character is drawn to be handsome, in the look of the series; a face never loses its eyes. One line leads in, one reaction leads out. Show the design on a sheet before it goes into the film (28 December 2026).
- **Bác Big Ben** (`linh-dau/t21/tp.js`, `bigBen()`): a dial with a face, the pivot is his nose, white moustache, hard of hearing; the hour hand cups his ear. Voice `ben` (lowered in `voice.py`). **The dragon bridge** (`engine/caurong.js`: `bridge`, small or far away `bridgeFar`; episode 1 uses it through `dragon` in `sets1.js`) is a symbol of the city and sacred to people there (the owner, 28 December 2026): it is drawn as it is, steel, still, its eye a heart that can be read at every size, fire at midnight; never a joke, a mount or a prop, no card or stamp over its head. **The duck in flight** with a rider: `vitBay` in the same file, `fly()` in `t21/main.js`. In the same files: six kinds of fireworks (`shell`, `programme`), clocks with arms (`clockMan`), the globe with its line of midnight (`globe`), the river Hàn by night and at noon, Dubai, Paris, London, Times Square.
- **Thầy's house**, his notebook, the receipts, 1996 and young Thầy: `sets13.js` (episode 13).
- **Sếp** (round, bald, braces), **anh khách** (moustache, trusts everybody), **anh Tám** (conical hat, ducks), **Mr Carter**, **bé Bin** (seven, yellow cap), **lá thư** (an envelope with a paper hat and a shield), **the duck** that turns like a real one (`vit`), the guard's uniform: `films/linh-dau/engine/cast1.js`.
- Voices are in `cast/` (synthetic, designed from text). Keep them; design new ones for new people with `tools/design_cast.py`.

## 3. Starting

Copy `films/linh-silent` to `films/linh-<term>` without `out/`, `voice/`, `events.json`, `poster.jpg`, `subtitles_vi.srt`, `CREDITS`, then `films/linh-series/tools/sync.sh linh-<term>` for the newest engine.

`films/` is ignored by git: `git add -f`, without `out/` and without mp4 files.

Files of a film: `story.js` (one timeline: shots, lines, pauses), `lines.json`, `picks.json` (takes used), `main.js` (one function per shot, captions, sound events), `engine/`, `audio/` (`score.py`, `foley.py`, `mix.py`, `mix.json`), `tools/`, `TREATMENT.md`, `FACTS.md`.

| Step | Command |
|---|---|
| Once per machine | `films/linh-series/tools/moi.sh` in the background: library, voice model, recogniser, voice converter, sound library (3–10 min, 16 GB). Then `films/linh-series/tools/kiem.sh`: one frame and the sound of every film against the samples in `kiem/`; it must say `ALL-SAME` |
| Sound library | comes with `moi.sh` (`$SFXLIB`, set by `env.sh`; index: `INDEX.md` in it). Keep to CC0 sounds. A sound another film has used: `tools/sfxfrom.py <film>` |
| Record | `. films/linh-series/tools/env.sh; cd films/X/tools; $TTSPY takes.py --seeds 1` (about 20 s a line; one process only, two run out of memory) |
| Hear | `$TTSPY $T/hear.py $WORK/tts/wm out/takes/*.wav`: retake what comes back wrong with other seeds, or reword it. Lines under three syllables come out garbled: add words. English terms: a part `"en3:Term"` says it three times; pick with `"id-1#1"` |
| Voice | `$T/prov.py <film dir>` → `out/prov.json` → `picks.json`; `tools/voice.py`; delete `voice/words.json`, then `$TTSPY tools/words.py $WORK/tts/wm`. A few new lines in a finished episode (its older takes are not in git): record them, add them to `picks.json`, then `$TTSPY $T/addvoice.py X id …` |
| Look | `films/linh-series/tools/look.sh X sheet.jpg` (every shot with its name); `$T/shots.sh X .55 a.jpg`, `W=300 $T/strip.sh X b.jpg shot:0:2:.083` |
| Text | `node $T/read.mjs films/X .125 4` (reading time) |
| Build | the sound `films/linh-series/tools/sound.sh X`, then picture and files for the page `films/linh-series/tools/queue.sh X Y …`; or `$T/make.sh X` in the background, about 5 min |
| Repair one shot | picture only, same length: `node films/linh-series/tools/patch.mjs X <shot> …`, then `tools/publish.sh X <name>` (a minute and a half instead of a whole render) |
| Hear the mix | `$TTSPY $T/mixhear.py $WORK/tts/wm out/mix.wav 0 60` |

Never record and render at the same time. Voice at least 7 dB over the music; no big hit on the key word of a line. −14 LUFS.

## 4. Motion and direction: check this on every shot, at one drawing per step

Viewers notice a broken body before anything else. For every shot, step through at 1/12 s and look at each person:

1. **Bones**: upper arm, forearm, thigh and shin keep their length. Elbows and knees bend one way only. Nothing curves like a noodle, no hand grows out of a sleeve, no arm crosses the face unless it means to.
2. **One direction**: feet, knees, hips, chest, arms and face agree. Somebody who walks left has feet, knees and nose pointing left. A turn starts with the eyes and passes down to the feet.
3. **Faces**: both corners of the mouth level unless it is a smirk; four clean mouth shapes; features stay inside the outline; a face in profile is drawn as a profile (nose, then lips that stand out from the edge, then chin).
4. **Contact**: a straw ends between the lips, a pen on the line, a hand on the handle, feet on the floor, fists on the wood. Weight goes down before it goes up. **Nothing hangs in the air**: every sheet, tin, phone, sign and calculator is held by a whole hand with an arm behind it (`holdSheet`, `holdBig`, `bigArm`, `fingerAt`; RIG.md). Loose fingers drawn at the edge of a phone were the fault viewers saw most.
5. **Depth**: nobody stands inside a wall, a table or another person. Long walls are cut into pieces so that they sort properly.
6. **Hands** in front of the chest or beside the body when they do nothing; they move from pose to pose and rest there, never on a sine wave.
7. **Smoothness**: no limb jumps between two drawings unless there is a cut or a smear.
8. **Composition**: heads are not cut by the frame, nobody hides behind a subtitle or somebody's back, the subject is large enough for a phone.

**Times of day**: `setTod('night' | 'dawn' | 'day')` in `sets10.js` changes everything outside Linh's house. A shot that calls `stars()` or `horizon()` needs a camera first (`R.cam3`), or it fails when it is drawn alone.

**A child's or a parent's lone English word**: record it with `en3:`, then hear every utterance by itself in English; a take that falls apart into two words is joined with `"x-2#0-1~0.05"`.

**Frames of drawn figures**: `person({ y, s })` puts the feet at `y`; the head is at `y - s × (leg + torso + neck)`: about 360 (Linh), 390 (Khoa, Minh), 550 (Thầy), 380 (Yên), 290 (Na). Aim the head at y 750–950, so that the captions at 1500 fall on the chest.

## 5. Law

Check every claim. Vietnamese law sites may be blocked: use search results, cite the article number, keep sources in `FACTS.md`, and tell the owner that a lawyer should compare with the official text. Simplify, but never teach a false rule; put the exceptions in `FACTS.md`.

## 6. Delivering

Watch the finished file frame by frame (`tools/fin.sh film.mp4 out .27 .5 14 140`: a picture every half second, look at every hand; then `tools/grab.sh` for the doubtful ones, large; no black frames, length, −14 LUFS), then send the mp4, the subtitles and a poster made from the strongest frame. Commit the sources to your own branch and push. Report in Vietnamese, briefly: what to check by ear, which articles to verify, which credit line must be pasted (anything that is not CC0).
