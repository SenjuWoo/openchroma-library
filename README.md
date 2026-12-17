# OpenChroma community library

These are lighting effects for [OpenChroma](https://github.com/SenjuWoo/OpenChroma), shared by its users. Everything here is CC0, so you are free to use, change and share it.

## Using it

The library is off by default. To use it:

1. In OpenChroma, open **Settings → Community** and turn on the community library.
2. Open **Library → Community**, pick an effect and press **Get**.

The app reads `index.json` and the effect files you choose, and nothing else. Every download is checked against the size and SHA-256 listed in the index before it is saved.

## Sharing an effect

- **From the app:** open **Library → Community → Share one of yours**. This opens a new issue here with the effect's share code filled in.
- **As a pull request:**
  1. Add your `.ocfx.json` file to `effects/`.
  2. Run `python tools/build_index.py`.
  3. Open a pull request with both changes.

Before you share:
- Effects must use the file format described in the OpenChroma docs (`docs/effect-format.md`).
- They must be your own work.
- They are published as CC0.

Maintainers check each submission with the app's own validator before merging:

```
OPENCHROMA_LIBRARY_DIR=<path to this folder> cargo test -p chroma-studio -- --ignored library_folder_is_valid
```
