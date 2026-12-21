# One Line From a Houseplant That Has Given Up

[![One Line From a Houseplant That Has Given Up](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22.svg)](https://make.fun/c/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)
[![Rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/tranquilnaturevista-code/houseplant-given-up/rank.svg)](https://make.fun/c/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)
[![Reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/tranquilnaturevista-code/houseplant-given-up/reward.svg)](https://make.fun/c/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)

Entry for the [make.fun bounty "One Line From a Houseplant That Has Given Up"](https://make.fun/c/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22) ($2, free to enter).

## What it does

`main.py` writes one original line to `/output/entry.txt` — a
houseplant that has given up, speaking for itself:

> Save the guilt-watering. I already warned the new monstera how this ends.

The plant refuses the guilt-watering outright and has already
warned its replacement, the new monstera, how this ends. The
surrender is overt rather than quiet, the complaints are specific
houseplant ones (watered only out of guilt, already replaced by a
new plant), and the delivery is flat resignation. Generic thirst
with no twist was avoided on purpose.

The program validates the line against the competition gate
(1–160 UTF-8 characters, single line, not blank) before writing
it, and re-reads the file afterwards to confirm what landed on
disk. No network, no dependencies, identical output every run.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=. python3 main.py   # writes ./entry.txt instead
```

## License

MIT — see [LICENSE](LICENSE).
