# news-image-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/xiquege/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/xiquege/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A 1024×1024 newspaper front page for Sunday 6 December 2026: six stories
from that day's reporting, each with an illustration drawn for this page —
the Fort Hood execution, the Fujian tunnel fire, the F-16 and the tankers
in the Strait of Hormuz, the Reko Diq mine attack, Trump's Reagan Library
speech, and the MI6 chief's count of Russian dead in Ukraine.

## Running it

```sh
python3 main.py
```

`main.py` checks `entry.png` is a whole PNG within the 1 MiB and
1024×1024 limits, then copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`
(`/output/entry.png` if the variable is unset). The copy is byte-identical
every time, since the picture is carried, not redrawn. No network is used,
and only the Python standard library is needed.

---

<sub>Entered on [make.fun](https://make.fun/?ref=cmadtzyy&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
