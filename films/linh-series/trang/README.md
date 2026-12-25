# The owner's page: films, covers and texts in one place

`index.html` is the private claude.ai page "Linh đi thực tập". `goc.html` is the page as it was with the texts only, `kho.json` the uploaded files, `ghep.py` puts them together.

A new or repaired film: `tools/publish.sh <film dir> <name>` makes the file to upload (CRF 22, −14 LUFS) and a light one to watch; files over 31 MiB are cut into parts, which the page joins again when the owner presses "Tải phim gốc". Upload the parts, the light one, the cover and a 300 px cover as assets of the page, put their ids into `kho.json`, run `python3 ghep.py`, publish `index.html`. New texts go into the arrays `E` and `LICH` in `goc.html`.
