# Character rig 4

`chars.js` draws people, `act.js` moves them, `core.js` (`fig`) makes them live, `room.js` (`put`, `actor`) places them in the 3D set. Test sheets: `FILM=linh-dau node tools/snap.mjs "test.html?v=2&who=linh" out.png 1900 1800` (every arm pose; `&b=1` for hands near the body and a run; who = linh, thay, sep, khach, carter); the older ones: `node films/linh-series/tools/snap.mjs "test.html?v=0" out.png 1900 1560` (0 turns, 1 walk, 2 run, 3 cup, 4 poses, 5 kneel, 6 reach, 7 faces).

**Direction**
- In a set: `actor(x, z, fig('linh', t, { dir }))`. `dir` is where the body faces in the world (0 towards −z, PI towards +z, as the camera's yaw). Chest, hips, knees, feet and head all follow. `turnHead` adds a turn of the head only.
- Drawn straight on the screen with `person({ x, y, s, … })`: `turn` is the head, `body` is chest to feet (it follows `turn` if you leave it out). −1.5 is screen left, 0 at us, 1.5 screen right.
- `back: true` only for `person()`; `put` works it out.

**Arms** (new in rig 3; what an episode says stays the same: `h`, `e`, `pose`, `ang`, `hold`, …)
- `armL` / `armR`: `{ h: [dx, dy], pose }`. `armL` is always the arm on the left of the screen. `h` is the middle of the hand measured from the shoulder, y down. Reach is about 150 units (Linh), 160 (Khoa), 175 (Vy), 218 for Thầy, whose `h` is multiplied by 1.25. Further away the arm is straight and stops.
- **One piece from shoulder to finger tips.** The bones end at the wrist (`armIK`), the palm goes on from there. Fore-arm and hand are inked together, then painted together (`armLimb` → `ink` / `paint`, handed to `hand()`), so no line crosses the wrist and nothing sticks out behind a turned hand. Never draw a fore-arm and then a `hand()` on top of it.
- **The sleeve is sewn on**: over the shirt it is closed by a thin seam, the heavy line is only for the outside of the arm. A hand folded back over its own sleeve lies on top of the sleeve. A long sleeve (`sleeveLong`) ends in a cuff. The shoulder rises with a raised hand.
- **Hands** have a palm, four fingers and a thumb: `HANDS` holds the poses `open`, `relax`, `fist`, `grip`, `point` in units of the hand's size. `ang` turns the hand; the wrist bends no more than 77°. `s` > 1 brings the hand towards the lens.
- The elbow finds its own place: beside the ribs for a hand held out, out to the side for hands in front of the chest and for raised hands. `e: [dx, dy]` only when a pose needs it somewhere. `exact: 1` keeps the hand exactly on `h` (both hands on one sheet of paper); otherwise a hand right in front of its elbow is moved up to 20 units so that the fore-arm stays an arm.
- From the front both arms lie over the body; in profile the far arm goes behind it. `front: true` puts a hand in front of the face, `back: true` behind the body, a hand above the chin goes up beside the head by itself.
- Props: `hold(x, y, ang)` in front of the hand, `behind` behind the fingers, `under` behind the arm. Something that hides the arms (a poster, a shirt held up): draw the person, then the thing, then the same person with `only: 'hands'` for the fingers over its edge.
- A closed hand (`grip`, `fist`) with `hold` closes round the thing: the thing is drawn first, the fingers over it (`cover: true` for something that really hides the hand). A raised hand passes the head on the outside, never into the hair (`front: true` or `exact: 1` keep it where you said).
- **Two hands on one thing**: `...holdSheet(who, { y, w, h, at, up }, draw)` for somebody who faces us with a sheet, a board, a purse, a piggy bank: both hands on its edges, the fore-arms behind it. `draw()` works in the thing's own space.
- **Close-ups**, an arm that comes in from outside the picture: `bigArm(from, x, y, ang, r, col, pose, lw, flip, w0, w1)`; `sleevedArm(…, slv, { k, cuff, slvS })` in a long sleeve; `fingerAt(from, tx, ty, r, col)` for a finger whose tip lands on a button; `holdBig('back' | 'front', w, h, col, { side, y, k, from })` for a hand round a big phone, called before and after the phone is drawn. `phone()` in `sets10.js` has its own. `prone(P, x, y, s)`: flat on the floor, chin on both hands. **Never draw fingers without their hand.**
- **Praying**: `...prayer(who, { y, hold })`, palms pressed together, elbows out; `hold(x, y)` draws the joss sticks between them (episode 10.1). The pose is `pray`.
- On a scooter the hands hold the grips: `rideSide`, `rideFront` (`sets10.js`), `twoUp`, `sideScoot` (`sets7.js`) place them. Ông Trời's sleeves (`troi` in `sets5.js`) hold a real arm.
- Good hands: at rest `[±12, 140]` `relax`; fists `[±46, 40]`; explaining `[±60, 36]`; surprise `[±84, −92]`; pointing sideways `[96, −30]`; phone `[30, −60]` `grip`.

**Shoulders** (rig 4, 27 December 2026; the owner: "nhìn cái tay méo"). Until rig 3 the two shoulders slid towards the middle of the chest and *past each other* as the body turned, so that at `body` .6 to 1 both arms grew out of the front of the shirt and covered its print. Now they are two points on a chest that turns: the nearer one stays on the side we look at, the farther one goes behind the far edge of the chest, and only in profile (`body` over 1.05) do both lie in the middle. A gesture is measured from its own shoulder; what touches something (`exact`, `front`, half way for a cup) is still measured from the old place, so nothing that was in contact has moved. Look at `test.html?v=10&who=linh` (turns × poses, also `&side=-1`, `&back=1`) and `?v=11` (large) after every change.
- **Sh!** `armL: { lips: true }`: the finger stands on the lips, wherever the head is. Never aim a pointing hand at a mouth by numbers.
- **One gold tooth**: `mouth(…, { gold: .22 })` or `P.gold` colours one tooth of the row. Never lay a square over a mouth.

**Legs**: standing needs nothing. `legL` / `legR: [dx, dy]` move an ankle (y up is negative); the knee bends the right way. `kneel: true` is one knee on the floor, towards the side the body faces. `heels: true` for heeled shoes.

**Walk and run**: `...walkP(phase)`, `...runP(phase)`, one stride = 2π; spread them first, then your own arms. They look right from any side: seen from the front the feet lift, from the side they travel. Match the ground: a step is about 0.45 m walking (`phase = metres * 7`), 0.95 m running.

**Milk tea**: `armR: CUP({ level })` in front of the chest, `SIP({ level })` with the straw between the lips. Go from one to the other inside `act()` and the arm travels. Never draw a cup in a hand by yourself, except beside the body to keep the print on the shirt free: `strawOnly: [dx, dy, tea]` draws the straw from the lips to the lid, `behind` the cup (Linh in `kenh/nguoi.html`).

**A full stomach**: `belly: 1` (0 … 1). The shirt itself swells, with its own shade and a hem gathered at the hips; from the side it swells forwards. Never lay a round shape over the shirt. Two hands on it: `armL: { h: [6, 84], pose: 'relax', front: true }`, `armR: { h: [-6, 84], … }`. Keep it on in every shot until the story has moved on.

**Faces**: the outline is still, only the features travel. The mouth has four shapes chosen from the voice. `mouth: { sm, o, w, skew }`, `loud` for a wide mouth. A true profile (nose, lips at the edge, chin) is drawn by hand for a close-up: see `profile()` in `sets8.js`.

**Timing**: bodies move on ones (`q` in `act.js` is 1/24 s), lips and the boil on twos (`q12`). Somebody who turns round passes through the front: move `dir` with an ease over .3 s, never switch it.

**Check**: `node tools/ik.mjs` moves a hand over its whole reach and lists the places where the elbow would jump (37 of 15,392 on 25 December 2026: a hand that crosses exactly in front of its own elbow). `node tools/bones.mjs films/X` does it for a film: joints that jump and bodies that flip. `tools/big.sh` makes contact sheets large enough to judge hands. Then look at `strip.sh` with step .083.
