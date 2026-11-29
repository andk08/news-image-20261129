# News Image — Sunday 29 November 2026

[![Rank](https://make.fun/badge/news-image-20261129/andk08/news-image-20261129/rank)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/andk08/news-image-20261129/reward)](https://make.fun/bounty/news-image-20261129)
[![Entries](https://make.fun/badge/news-image-20261129/andk08/news-image-20261129/entries)](https://make.fun/bounty/news-image-20261129)

Entry for the make.fun bounty [Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129).

One newspaper-style front page summing up Sunday 29 November 2026 in six
stories: Spain's snap election, the blast beside a school in Asadabad
(Afghanistan), the airstrike on a wedding in Moe Bye (Myanmar), the
Russia–Ukraine drone war and Moscow talks, Israel's unity-government offer,
and the record US Black Friday online sales of $13.1 billion.

## How it works

`render.py` draws `entry.png` (1024×1024) with Pillow and DejaVu fonts.
`main.py` (Python 3.13, standard library only, no network) copies that image
to `$MAKEFUN_OUTPUT_DIR/entry.png`. The output is byte-identical on every run.

```sh
python3 render.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
