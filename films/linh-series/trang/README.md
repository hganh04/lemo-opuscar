# The owner's page

`index.html` is a private claude.ai page with the films, covers, texts and posting plan. `goc.html` holds the texts, `kho.json` the uploaded files, `ghep.py` puts them together.

There are **three pages**:

- "Linh đi thực tập: áo Khoa Luật mới" (slug `6eee15a2-b105-42ce-9e50-b24f0f1671d8`): the films with the faculty's shirt in its second cut (27 December 2026). The files in this folder belong to it.
- "Linh đi thực tập: áo Khoa Luật" (slug `53aca654-bd7a-4ddc-b2b0-c01d7c6e834e`): the first cut, which the owner found ugly. Its files: commit 9cf3705. Kept until the owner says it may go.
- "Linh đi thực tập" (slug `3c93956a-1f3d-4265-b470-307b396162c8`): the films in the university's shirt, kept as they were. Its files: commit d29ee25 on claude/youthful-dirac-i2aczm. Four short films there (Default, Frustration, Remedy, Good faith) show the faculty's shirt too; the rest of that page does not. Do not publish this folder's `index.html` on either of the older pages: its ids belong to the newest one.

New or repaired films: `tools/sound.sh <film>` when the words changed, then `WEB=<folder> tools/queue.sh <film> …` (picture and files; it skips a film whose `out/video.mp4` exists). Files over 31 MiB are cut into parts, which the page joins again when the owner presses "Tải phim gốc". The upload tool takes files from the project folder only (`films/linh-series/web/`, ignored by git), 64 MiB a call. Then `tools/thay.py <key> <name> <light id> <part id …>` writes `kho.json`, builds `index.html` and prints the ids nothing uses any more: publish `index.html` first, delete those after. Covers: `tools/covers.sh`, then publish `bia/` and `nho/`. New texts go into the arrays `E` and `LICH` in `goc.html`. `kho.py` rebuilds `kho.json` from a list of assets.

A page may hold 1 GiB of assets; one page holds the 21 films once (1.055 GB of 1.074), so a film is replaced one at a time, and episode 15 needs room made first.

**Episode 8 is done (28 December 2026).** The owner asked for it: the page has the film of branch `claude/serene-gauss-9wv381` (rig 4, second script, and Khoa's fourteen million futures; 179.7 s), its new cover and its new hook. Do not put an older film 8 over it. It was squeezed to fit (`CRF=25.3 PRE=slower tools/publish.sh …`); about 2 MB are free.

**Episode 4 is done (28 December 2026).** The owner asked for it: the page has the film of branch `claude/relaxed-babbage-kl4yo8` (rig 4 and "dự án ma"; 150.5 s); cover and texts are unchanged. Do not put an older film 4 over it. The film to post is CRF 23 as usual, only the preview was squeezed (CRF 30) to fit; about 1.4 MB are free. Published over the live `index.html` with its own line about "cô Sáu" (episode 9), because the page still holds the older film 9.

**Episode 3 is done (28 December 2026).** The owner asked for it: the page has the film of branch `claude/dazzling-einstein-tzslrw` (rig 4 and the dance of milk and coffee; 156.6 s), its cover drawn again and a line in its music credit. Do not put an older film 3 over it. The film to post is CRF 23 as usual, the preview was squeezed (CRF 34) to fit; about 0.09 MB are free, so the next film needs its old files deleted first, and may not be larger than they were.

**Waiting (27 December 2026, night), for the other 19.** All 22 films were made again on branch `claude/eloquent-galileo-swhcev` with rig 4 (shoulders and arms) and sent to the owner; the page still holds the older files of every film, the short film of 23 tháng Chạp (key `8-2`) included. It is full (1.0737 of 1.0737 GB), so a new file only fits after an old one has been deleted, and the owner had not answered yet whether the old ones may go. When the owner agrees: rebuild with `tools/queue.sh` if the finished files are gone (they are not in git), replace the films one at a time with `tools/thay.py`, publish all of `bia/` and `nho/` (covers are already drawn again), and change these texts in `goc.html`: the riddle of episode 13 becomes "Đố bạn: trước khi soi gương, có mấy chỗ cho biết chiếc ghế trống đang có người ngồi?"; the length of episode 13 in `ghep.py` becomes 2 phút 53. "Cô Sáu" is already "cô Ba" in `goc.html`, not yet on the page.
