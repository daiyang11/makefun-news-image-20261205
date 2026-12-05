# The World in One Image — 5 December 2026

[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/daiyang11/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/daiyang11/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One 1024×1024 image summing up the world news of Saturday, 5 December 2026:
six stories from Russia, Ukraine, Asia, Indonesia, Gaza and the climate,
plus the day's sport. Built for the make.fun
[news-image-20261205](https://make.fun/bounty/news-image-20261205) bounty —
$100, 50 places, free entry, closes 7 December 2026 at 08:00 CST.

Several of these stories broke on 2–4 December and were still leading the
news on 5 December.

## How to run

```sh
pip install -r requirements.txt
python3 generate.py   # renders output/entry.png (build time only)
python3 main.py       # copies output/entry.png to the output directory
```

`main.py` uses only the Python standard library. It copies the
pre-rendered `output/entry.png` to `$MAKEFUN_OUTPUT_DIR` when that is set,
otherwise to `/output` when it exists, otherwise to a local `output/`
folder. It verifies the PNG magic bytes and prints the bytes written.

## The six stories

| # | Story | Source |
|---|-------|--------|
| 1 | Blast at Russia's Sarov nuclear-weapons research centre kills five staff; officials say the blast hit a conventional-munitions workshop and there is no radiation risk. | AP |
| 2 | Russian strikes kill at least 25 across Ukraine, 10 of them in Kyiv, damaging the German embassy and the National Opera House, where an 80-year-old orchestra musician died. | BBC |
| 3 | Kim Jong Un ends a 1–3 December state visit to China and returns to North Korea after meeting Xi Jinping; both sides agree to tighten ties. | AP |
| 4 | Riots over Papua self-rule kill at least 62, injure 69 and force more than 11,000 people to flee. | Al Jazeera |
| 5 | A winter storm floods Gaza displacement camps, drowning five-year-old Samir Al-Najjar and damaging more than 20,000 tents; aid groups urge shelter supplies to be let in. | Al Jazeera |
| 6 | The WMO says the strongest El Niño on record will almost certainly persist into 2027, prolonging extreme-weather risk, and 2027 is set to be even warmer. | The Hindu |

## Sport

Baroda and Andhra reach the Syed Mushtaq Ali Trophy final; Suryakumar
Yadav passes 10,000 T20 runs. (ANI)

## Sources

- AP, "Five Dead in Explosion, Fire at Nuclear Arms Research Center in Russia" — <https://www.fireengineering.com/technical-rescue/firefighter-hazmat/five-dead-in-explosion-fire-at-nuclear-arms-research-center-in-russia/>
- BBC, "German embassy in Kyiv damaged as 25 killed in Russian attacks across Ukraine" (report as carried by Ada Derana) — <https://adaderana.lk/news/252634>
- AP, "Kim Jong Un gets a look at China's urban development as he wraps up a rare state visit" — <https://www.barchart.com/story/news/9112308/kim-jong-un-gets-a-look-at-chinas-urban-development-as-he-wraps-up-a-rare-state-visit>
- Al Jazeera, "Indonesian police report at least 62 people killed in Papua unrest" — <https://www.aljazeera.com/news/2026/12/4/indonesian-police-report-at-least-62-people-killed-in-papua-unrest>
- Al Jazeera, "Five-year-old boy drowns in Gaza as winter storm floods worsen" — <https://www.aljazeera.com/amp/news/2026/12/3/five-year-old-boy-drowns-in-gaza-as-winter-storm-floods-worsen>
- The Hindu, "Supersized El Niño to persist into 2027, prolonging extreme weather risk: WMO" — <https://www.thehindu.com/sci-tech/energy-and-environment/supersized-el-nino-to-persist-into-2027-prolonging-extreme-weather-risk-wmo/article71774650.ece>
- ANI, "SMAT 2026: Baroda-Andhra set title clash; Suryakumar's 10,000 T20 runs milestone" (via The Tribune) — <https://www.tribuneindia.com/news/sports/smat-2026-baroda-andhra-set-title-clash-suryakumars-10000-t20-runs-milestone-fifties-from-dhull-rasheed-badoni-jitesh-highlights-of-day/>
