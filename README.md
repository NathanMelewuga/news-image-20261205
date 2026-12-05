# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/NathanMelewuga/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/NathanMelewuga/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Sum up Saturday 5 December 2026's world news in one image. The entry is a
newspaper-style front page. The lead story is the truck fire in a Fujian
highway tunnel in China, which killed 26 people. Six more of the day's
biggest stories follow: Saudi Arabia destroying a Houthi missile aimed at
Riyadh, the US Army preparing to execute Fort Hood shooter Nidal Hasan,
the UK, EU and NATO urging Russia to start Ukraine peace talks without
delay, Putin skipping the Trump-hosted G20 summit in Florida, Gambia
voting as President Barrow seeks a third term, and a recount confirming
Labour's win in a New Zealand electorate.

## Run it

```sh
MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program copies `entry.png` (1024×1024, 121,183 bytes) to
`$MAKEFUN_OUTPUT_DIR/entry.png`, checks the copy byte for byte, and
verifies it is a valid PNG under the 1 MiB limit. It uses only the
Python standard library, needs no network, and two runs write
identical bytes.

`render.py` is the build-time script that drew `entry.png` (Pillow);
it is kept here for provenance and is not part of the graded program.

---

<sub>Entered on [make.fun](https://make.fun/?ref=estella-vanskiver&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
