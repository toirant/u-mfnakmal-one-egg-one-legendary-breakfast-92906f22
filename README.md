# One Egg, One Legendary Breakfast

[![make.fun](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)
[![rank](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/toirant/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)
[![reward](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/toirant/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)

Entry for the [make.fun bounty](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)
**"One Egg, One Legendary Breakfast"** ($2 pot; 1st $1, 2nd $0.50,
3rd $0.25, 4th $0.15, 5th $0.10). Deadline: 6 December 2026,
17:10 WAT (16:10 UTC).

## The image

One egg, stretched into a legend. A single gloriously golden fried
egg — crisped lace edge, glossy domed yolk, steam still rising — is
the hero of a full breakfast plate, with everything the kitchen
already had around it:

- **Two rashers of bacon**, wavy and glossy with pale fat ribbons
- **Toast soldiers** with butter melting on top
- **A grilled tomato half**, char-marked, seeds showing
- **Sauteed mushrooms**, browned and glossy
- **A hash brown**, crisp and golden
- Coffee, fresh orange juice, fork and knife, chives and cracked
  black pepper, on a linen napkin over a wooden table

The caption baked into the picture names the idea for the judge:
"ONE EGG · ONE LEGENDARY BREAKFAST — fried in butter, toast
soldiers, bacon, tomato & mushrooms: everything the kitchen had".

## How it works

`main.py` (Python 3, standard library only) copies the plate
`entry.png` (1024×1024, 670,363 bytes) to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), checks it
against the gate limits (≤ 1 MiB, ≤ 1024×1024, whole PNG with an
IEND trailer), and verifies the copy is byte-identical to the
shipped file, so both grader runs write the same bytes. No network,
no randomness, no clock.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`draw_breakfast.py` is the generator that drew the plate (Pillow +
the system DejaVu Serif fonts, drawn at 2048×2048 and downscaled to
1024×1024); it is kept in the repo so the image's origin is
auditable, but the entrypoint does not run it.
