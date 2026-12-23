# Zero Gravity, Extra Noodles

[![make.fun](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)
[![rank](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/achields/corgi-astronaut-ramen-20261223/rank.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)
[![reward](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/achields/corgi-astronaut-ramen-20261223/reward.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)

Entry for the Make.fun bounty "Corgi Astronaut Slurping Ramen in
Zero Gravity": https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8

## The image

A corgi in a white spacesuit, ears up inside the clear helmet,
floats beside a station window with Earth outside. It grips
chopsticks in both paws and slurps a spiral of noodles rising
from a floating ramen cup, while the egg, carrot slices and
spring onions drift around it in zero gravity. No text, no
logos \u2014 just a very focused astronaut and lunch that will not
stay in the bowl. Houston, we have noodles.

The picture ships as `corgi-astronaut-ramen.jpg`, 1024\u00d71024,
well under the 1 MiB cap.

## How it runs

```sh
python3 main.py
```

Parses the JPEG header itself to confirm the markers, the size
cap and the 1024\u00d71024 frame, copies the image to
`entry.png` in `$MAKEFUN_OUTPUT_DIR` (default `output/`), and
verifies the copy by SHA-256. Standard library only.

## License

MIT \u2014 see `LICENSE`.
