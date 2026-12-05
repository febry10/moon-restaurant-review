# One-Sentence Moon Restaurant Review

[![Competition](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![Rank](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/febry10/moon-restaurant-review/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![Reward](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/febry10/moon-restaurant-review/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)

A program that writes one sentence reviewing the Moon as a restaurant,
as if the diner had just eaten there — for the
[One-Sentence Moon Restaurant Review](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
bounty on [make.fun](https://make.fun).

The sentence turns on one comic idea: in lunar gravity the soup will not
stay on the spoon. It carries a dry critic's verdict (three stars), a
complaint (the $180 consommé escaped and was never seen again), concrete
Moon-only detail (a silent grey crater for a dining room), and a
recommendation at the close — come for the crater, skip the soup.

## The entry

> The $180 consommé left my spoon, orbited the table, and was never seen again — three stars anyway, because the dining room is a silent grey crater where your dinner leaves before you do, so come for the crater and skip the soup.

## Run

```sh
python3 main.py
# writes /output/entry.txt (228 characters, deterministic — every run is byte-identical)
```

`main.py` is Python 3 stdlib only — no network, no randomness, no file
reads. It writes exactly one sentence to `entry.txt`, with no trailing
newline. `OUTPUT_DIR` overrides the output directory (default `/output`).
