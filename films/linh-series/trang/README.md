# The owner's page: films, covers and texts in one place

`index.html` is the private claude.ai page "Linh đi thực tập". `goc.html` is the page as it was with the texts only, `kho.json` the uploaded files, `ghep.py` puts them together.

A new or repaired film: `tools/publish.sh <film dir> <name>` makes the file to upload (CRF 22, −14 LUFS) and a light one to watch; files over 31 MiB are cut into parts, which the page joins again when the owner presses "Tải phim gốc". Upload the parts, the light one, the cover and a 300 px cover as assets of the page, save the list of assets as JSON, run `kho.py <list.json>` (writes `kho.json`, refuses a file that is not among the uploads), `bia.sh` and `python3 ghep.py`, publish `index.html`. New texts go into the arrays `E` and `LICH` in `goc.html`.

The page may hold 1 GiB of assets and uses 0.94 GB (26 December 2026). Replacing a film: upload the new files, point its `KHO` line at them (`edit_version`, after reading the live page: several sessions edit it), and only then delete the old files. Without room for both, delete the old light one first.
