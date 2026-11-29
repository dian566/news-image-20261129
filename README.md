# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/dian566/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/dian566/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Sum up 29 November's world news in one image: a one-page newspaper front page — "THE WORLD TODAY, Sunday 29 November 2026" — drawn from the headlines reported that day. Two nations vote (Spain's general election, Taiwan's referendum), Netanyahu offers his rival the top job in a unity government, a 5.0 quake rattles Los Angeles, a school blast kills 10 in Afghanistan, Alcaraz puts Spain in the Davis Cup final, and Gukesh vs Sindarov stands level at 2–2 in the world chess championship.

`main.ts` (Node 22, standard library only) copies the finished `entry.png` (1024×1024, 128,593 bytes) to `/output/entry.png`, checking it against the gate's limits first. `draw_entry.py` is the Pillow script that drew the front page from those headlines — run locally, no network, deterministic.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
