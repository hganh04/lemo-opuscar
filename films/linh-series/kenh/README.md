# The channel: "Trà Sữa Đổi Bổ Sung"

The owner's choice (28 December 2026, "hay hay hay"), after "Sai Một Ly". It plays on "luật sửa đổi, bổ sung": in Đà Nẵng "sữa" and "sửa" sound alike, and the films are full of milk tea. Slogan, by the owner: "Sai một ly, Law mười dặm" ("law" sounds like "lo"). "Linh đi thực tập" is a series on this channel.

| File | What for |
|---|---|
| `tra-sua-doi-bo-sung-logo.png` | 1600 × 1600, the avatar on YouTube and TikTok: Khoa and Minh laugh, Linh drinks her milk tea, orange rays |
| `tra-sua-doi-bo-sung-anh-bia.png` | 2560 × 1440, the YouTube cover: everybody laughs and waves; the big cup on the left, Thầy and Vy on the right (the owner wants him there). Phones keep the middle 1546 × 423, computers 2560 × 423, a TV all of it |

`trang/`: the owner's private page "Mở kênh Trà Sữa Đổi Bổ Sung" (https://claude.ai/artifact/GaKmgXmUdTZWRbe5bwvgzj, slug `7e203124-72d2-4231-9503-6028d106fbf8`): names, handles, descriptions, the launch post, answers to comments, the letter to the school, every picture (`trang/hinh/`: Facebook's cover, two posters, YouTube's watermark) and a list of steps with ticks (`viec` in its database). No text goes into the films for the channel's sake: the owner does not want the channel's name in them. `trang/sua-trang-phim.py` holds the text changes for the page with the films (a title for YouTube, a post and a button for Facebook, the channel's name filled in); `trang/ghep.py` of that page calls it last, so a page built from `goc.html` has them.

`bash ve.sh` draws them all again. `avatar.html`: the avatars (`?v=uong|cuoi|them|ngau|khoai&nen=cam|xanh|hong|duong|quan`); `nguoi.html`: the people on the cover; `ly.js`: the big cup; `kenh.html`: the cover; `chup.mjs` takes the pictures. Fonts: Phudu, Be Vietnam Pro (Google Fonts, SIL OFL 1.1).

**The characters are the owner's: always the rig of the films, never a new drawing of them** (28 December 2026: "bạn đổi hết mợ nhân vật rồi"). What makes them look good is what the films do: a close shot, a warm edge of light from the left (`#fff4cf`), a soft shadow on whoever stands behind, rays or a soft place behind them. Learned from the avatars of some ninety channels: big faces, one of them in front, the others over her shoulders, a plain bright ground.

Colours: cover bottle green `#0f4a3c`, milk tea `#e9b06c`, cream `#fff3dc`, coral `#ff8a5c` for the word "Law". "Sữa" is filled like a cup half drunk, because it belongs to "Trà Sữa" and to "Sữa Đổi Bổ Sung".

How it came about: the first logo and cover were "xấu quá" to the owner (too many small things, heavy black outlines on the letters, loud colours; commit 0307060). Of three new directions (commit ffed026: A Linh's face, B the ring of a cup on a contract, C a pearl out of its row) the owner chose A. With the name "Sai Một Ly": commit 70cbde9.

The avatar went through: Linh alone, worried (commit f5a7fa2, not playful enough); Linh with shining eyes and a bow (469fed2, "anime quá"); the three friends as whole figures on a flat ground (ba56431, "vẫn xấu quá, lên mạng mà học hỏi đi"); new drawings of the three (7c6de86, "xấu quá … đổi hết mợ nhân vật rồi"); then three with the films' own people (bbce89f): all laugh, eye the cup, look cool. The owner took the first "+ linh uống trà sữa", and for the cover "đổi lại tất cả cười toe và vẫy tay".

The three students wear the shirt of the Faculty of Law, by the owner's wish ("Lấy áo khoa Luật đi"): nothing may cover its three lines, and a phone's crop must keep them. In the avatars Khoa's and Minh's chests are half behind Linh's hair, so their shirts carry no print there (`khuat`): half a line would look like a mistake. No duck: the owner wants the name of the channel to have nothing to do with it.
