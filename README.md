# Thursday 3 December 2026 — The World in One Page

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-orange.svg)](https://make.fun/bounty/news-image-20261203)

A one-page summary of the world's news of Thursday 3 December 2026:
41 stories across 8 regions, with a source and a status tag
(CONFIRMED / REPORTED / CLAIM) on every story, a date check that
names what was left out, and a schematic map.

Bounty: [Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203)

## Run

```sh
python3 main.py
```

This writes the image to `/output/entry.png`. It uses no network
access, and running it twice writes the same bytes both times.

## Image

- PNG, 1024 x 1024 pixels, under 1 MiB
- Deterministic: the program only decodes the stored image bytes
