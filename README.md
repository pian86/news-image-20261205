# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/pian86/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/pian86/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A newspaper-front-page infographic summing up Saturday, 5 December 2026 in one image. Entry for the [make.fun](https://make.fun/bounty/news-image-20261205) bounty "Sum up 5 December's world news in one image" ($100 pool, 50 places paid).

## What it is

43 stories in one 1024×1024 image: 13 main story cards (each with a hand-drawn flat-vector scene, region and credibility tags, a "WHY IT MATTERS" line and its source), a UTC timeline, six big-number stat bars, a world map with numbered pins, 30 one-line stories, a DATE CHECK box, and a credibility legend.

1. **Latin America** — Mystery plane drops leaflets over Havana
2. **USA** — Bolton jailed for six months
3. **Europe** — Russia pounds Kyiv; German embassy hit
4. **Europe** — Ukraine fires 900+ drones at Russia
5. **Markets** — Bitcoin crashes below $50,000
6. **Tech** — Google, Mozilla ditch P-256 crypto
7. **Asia** — China fired satellite weapon at missile
8. **Asia** — India hikes repo rate to 6%
9. **Europe** — Lagarde to lead World Economic Forum
10. **Asia** — At least 62 killed in Papua unrest
11. **Middle East** — US destroys 2nd Iranian sea drone
12. **Sport** — Chess Game 9: wild draw in Geneva
13. **USA** — Fort Hood execution cleared for Saturday

Plus a markets strip (Dow 50,761, −0.77%; S&P 7,297, −1.47%; gold $3,810; Bitcoin ~$48,000). Sources: AP, Reuters, AFP, BBC, WMO, OECD, WEF, RBI, FIDE, Chess.com, CDC, Africa CDC, Xinhua, Al Jazeera, The Hindu, Straits Times. See `SOURCES.md` for the exact headlines and facts used.

## Run it

`main.py` (Python 3, standard library only) copies the pre-rendered
`entry.png` to `/output/entry.png`. It imports nothing beyond the
standard library, uses no network, and is fully deterministic — every
run writes the identical bytes.

```sh
python3 main.py
# writes /output/entry.png — 1024×1024 PNG, 179,753 bytes
```

The image was drawn beforehand with a Pillow program (`draw.py`,
see `BUILD_LOG.md`) and stored in this repository as `entry.png`;
the entrypoint only copies it, because the grading sandbox installs
nothing and has no Pillow. All scenes are drawn with code, not photos.
