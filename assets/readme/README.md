# The README pictures

| Picture | What it shows |
|---|---|
| `machine-light.svg`, `machine-dark.svg` | One agent as a working mechanism. The wheel's teeth are waves, and the catch lets one through at a time. |
| `apart-light.svg`, `apart-dark.svg` | The same agent pulled apart into its five parts. |
| `cast-light.svg`, `cast-dark.svg` | Ten of the characters, each as an object from their story. |

They are original artwork, drawn in code for Mythopraxis in December 2026, with no third-party images. GitHub shows the light or dark version to match the reader's theme.

The mechanism is a real one, a clock's anchor escapement. The wheel has 24 teeth, the catch spans four and a half of them, and each swing lets the wheel turn by half a tooth. The movement stops for readers who ask their system for less motion.

## Redraw them

Edit [`draw.py`](draw.py), then run:

```shell
pip install fonttools brotli
npm pack @fontsource/gfs-neohellenic && tar xzf fontsource-gfs-neohellenic-*.tgz
python assets/readme/draw.py package/files assets/readme
```

The lettering is [GFS Neohellenic](https://fonts.google.com/specimen/GFS+Neohellenic), under the SIL Open Font License. It is stored as outlines, so the pictures look the same everywhere and load no fonts.
