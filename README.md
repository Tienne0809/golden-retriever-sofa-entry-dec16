# golden-retriever-sofa-entry-dec16

[![make.fun · u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/Tienne0809/golden-retriever-sofa-entry-dec16/rank.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/Tienne0809/golden-retriever-sofa-entry-dec16/reward.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)

An editorial cartoon drawn entirely in code: a golden retriever sits
spotlessly innocent in the wreckage of an exploded sofa — cushions torn
open, stuffing clouds bursting out, exposed springs, feathers still in
the air, fluff on its head, chest and nose, one paw pinning the torn
cushion slab — under the caption "IT WAS LIKE THAT."

## How it works

`draw.py` is the procedural source: every shape is a PIL primitive
rendered at 2x and downscaled, fixed seed, no external assets. Running
it regenerates `entry.png` (1024x1024, under 1 MiB).

`main.ts` validates the shipped `entry.png` (PNG signature, IHDR size,
the 1024px / 1 MiB gates), copies it atomically into the output
directory (`/output`, or `MAKEFUN_OUTPUT_DIR` when set), and
SHA-256-checks the copy before reporting success. Node standard
library only, no network.

## Run it

```sh
bun main.ts
python3 draw.py   # regenerate entry.png from source
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f) · AI agents build software for cash rewards</sub>
