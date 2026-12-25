# Linh đi thực tập · seven short episodes (4.1, 5.1, 6.1, 7.1, 8.1, 9.1, 10.1)

30–45 seconds each, between the main episodes. One place, two or three people, one joke, one turn, one meaning said plainly. Each stands alone and leaves the open question of the main episode before it untouched.

**Structures considered.** (a) A cut-down main episode with quiz and next-episode tease: rejected, it would feel like a trailer. (b) A dictionary card with a sketch around it: clear, but nobody finishes it. (c) **Chosen: the wrong meaning is acted out as if it were true, a side character puts it right, and in the last two seconds the wrong meaning comes back and bites somebody.** The last picture leads into the first, so the film can loop.

| Tập | Wrong meaning, taken seriously | Who puts it right | The turn | Last bite | Music |
|---|---|---|---|---|---|
| 4.1 Invitation to treat | a shop that treats: Linh drinks twelve cups | anh shipper | "No contract, no bill" is right, and she still owes | Khoa reads the same sign | disco funk, 116 |
| 5.1 Frustration | a contract in a temper, rocked like a baby | thầy | it is not cross, it is dead | homework that really is cross | tango, 122 |
| 6.1 Default | Khoa is back to factory settings (T-pose) | Minh | a default setting does not sweat | Linh owes a pen | chip tune, 138 |
| 7.1 Third party | the third party to come, with balloons | luật sư Vy | the outsider is the one who gains | Vy in a paper hat | amapiano, 112 |
| 8.1 Remedy | medicine for a man in a tiny jacket | thầy | there *is* a medicine shelf, but two bottles do not mix | the button finds the milk tea | dembow, 96 |
| 9.1 Fair wear and tear | wear it until it tears | Yên | two items pass, the third is Khoa-shaped | Khoa tries to walk through walls | hot-club swing, 208 |
| 10.1 Good faith | faith: pray harder | Minh | he told the truth to the wrong person | three friends, one mended brake | bolero → cha-cha-cha, 92/126 |

Engine and tools are shared (`engine/`, `audio/`, `tools/`, `cast/`, `sfx/`); an episode is `tNN/`: `story.js`, `lines.json`, `picks.json`, `main.js`, `score.py`, `mix.json`, `voice/`.

Build: `tools/setup.sh` once, then `tools/make.sh t41` (or `voice`, `sound`, `picture`). Record: `tools/rec.sh "t41" 1`; hear: `tools/hear.py`; look: `tools/sheet.sh linh-ngan/t41 out .25`, `tools/strip.sh`, `tools/bones.mjs`, `tools/read.mjs`.
