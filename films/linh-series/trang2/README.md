# The owner's second page: episodes 15 to 20

"Linh đi thực tập: tập 15 đến 20", private, https://claude.ai/artifact/TvJSjeSY22HLHXpWfjbAdw (slug `d9fec668-f2c9-4e35-9ed7-7da23f31cf12`), made 29 December 2026: the owner said "Đưa lên hết cho tôi", the first page is full (about 0.9 MB free of 1 GiB), and nothing there was deleted. The two pages link to each other. This one uses about 240 MB of its own 1 GiB, so the next episodes fit here.

- `ghep.py` takes the first page's `../trang/index.html` (look, script, texts about the school), puts in the season's texts from `linh-phim/tools/loi.py` and the uploaded files from `kho.json`, and writes `index.html`, which is the live page byte for byte (version 1798560929-4a16). Build `../trang/ghep.py` first when the first page's look changes.
- `kho.json`: per episode `v` the light preview, `p` the parts of the film to post (32 000 000 bytes at most, joined again by the page), `mb`, `cb` bytes, `s` seconds, `ten` file name. The files come from `tools/queue.sh linh-phim/tNN`.
- `bia/` covers (`linh-phim/tNN/poster.jpg`), `nho/` the same at 300 px.
- The page declares `assets`, `db` (collection `dadang`, the "đã đăng" ticks: its own, not the first page's) and `downloads`; a new page needs `declare_capabilities` before the first upload.
- The days in the timetable (16 February to 5 March 2027, Tuesdays and Fridays) are a proposal of ours; the owner has not chosen them.

A new film for an episode: upload its files, change its line in `kho.json`, run `ghep.py`, publish `index.html`, and delete the old files last. A new episode: also its texts in `loi.py`, and `FILM` and `NGAY` in `ghep.py`.

The TikTok covers `tiktok/` and `tiktok-9x16/` come from `../tools/bia34.mjs`; see the end of `../trang/README.md`.

The covers were drawn again on 29 December 2026 (17:52 UTC, live version 1798566727-e19b) in the look of episodes 1 to 14, `bia/`, `nho/` and both TikTok sizes: blue plate on all six, the term on `bia/`, episode 17 from second 4.1. Do not put older covers back; they are in commit 8704c69.
