# Character rig 2

`chars.js` draws people, `act.js` moves them, `core.js` (`fig`) makes them live, `room.js` (`put`, `actor`) places them in the 3D set. Test sheets: `node films/linh-series/tools/snap.mjs "test.html?v=0" out.png 1900 1560` (0 turns, 1 walk, 2 run, 3 cup, 4 poses, 5 kneel, 6 reach, 7 faces).

**Direction**
- In a set: `actor(x, z, fig('linh', t, { dir }))`. `dir` is where the body faces in the world (0 towards −z, PI towards +z, as the camera's yaw). Chest, hips, knees, feet and head all follow. `turnHead` adds a turn of the head only.
- Drawn straight on the screen with `person({ x, y, s, … })`: `turn` is the head, `body` is chest to feet (it follows `turn` if you leave it out). −1.5 is screen left, 0 at us, 1.5 screen right.
- `back: true` only for `person()`; `put` works it out.

**Arms**
- `armL` / `armR`: `{ h: [dx, dy], pose }`. `armL` is always the arm on the left of the screen. `h` is the hand measured from the shoulder, y down. Reach is about 148 units (Linh), 160 (Khoa), 175 (Vy), 218 for Thầy, whose `h` is multiplied by 1.25. Further away the arm is straight and stops.
- The elbow finds its own place and never jumps. Give `e: [dx, dy]` only when a pose needs the elbow somewhere (chin on a fist, elbow on a table). There is no `bend` any more; old values are ignored.
- `pose`: `open`, `relax`, `fist`, `grip`, `point`. `ang` turns the hand. `s` > 1 brings the hand towards the lens.
- Props: `hold(x, y, ang)` in front of the hand, `behind` behind the fingers, `under` behind the arm.
- Layers sort themselves: the far arm goes behind the body unless its hand is in front of the chest; a hand above the chin goes up beside the head. `front: true` puts it in front of the face, `back: true` behind the body.
- Good hands: at rest `[±12, 140]` `relax`; fists `[±46, 40]`; explaining `[±60, 36]`; surprise `[±84, −92]`; pointing sideways `[96, −30]`; phone `[30, −60]` `grip`.

**Legs**: standing needs nothing. `legL` / `legR: [dx, dy]` move an ankle (y up is negative); the knee bends the right way. `kneel: true` is one knee on the floor, towards the side the body faces. `heels: true` for heeled shoes.

**Walk and run**: `...walkP(phase)`, `...runP(phase)`, one stride = 2π; spread them first, then your own arms. They look right from any side: seen from the front the feet lift, from the side they travel. Match the ground: a step is about 0.45 m walking (`phase = metres * 7`), 0.95 m running.

**Milk tea**: `armR: CUP({ level })` in front of the chest, `SIP({ level })` with the straw between the lips. Go from one to the other inside `act()` and the arm travels. Never draw a cup in a hand by yourself.

**Faces**: the outline is still, only the features travel. The mouth has four shapes chosen from the voice. `mouth: { sm, o, w, skew }`, `loud` for a wide mouth. A true profile (nose, lips at the edge, chin) is drawn by hand for a close-up: use `profile({ o, sm, lid, look })` from `profile.js`.

**Check**: `node films/linh-series/tools/bones.mjs films/X` lists joints that jump and bodies that flip. Then look at `strip.sh` with step .083.

**Added after episode 6 and 7 were repaired**: `armR: { hide: true }` leaves an arm out when the shot draws it itself close to the lens (use the exported `limb(shoulder, elbow, hand, w0, w1, w2, skin)` and `hand(...)`, never a bent noodle). Move an arm with `ss()` over at least .3 s, not with `popS()`: a spring makes the elbow jump. A phone or a rope someone holds is drawn by that arm (`hold`, `behind`, `under`), never by the shot, so that the two cannot come apart. A long wall is drawn first (`bias: 60` in its item) or cut into pieces, otherwise it paints over people who stand in front of it.
