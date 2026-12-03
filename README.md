# World News in One Image: Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/khaliefk/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/khaliefk/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

![entry](entry.png)

One editorial picture of the day's world news, drawn with Pillow in
`main.py`. The program writes `entry.png` (1024x1024, under 1 MiB) in this
repository and to the output directory. Where Pillow is missing, it copies
the bundled `entry.png` instead, so both runs write the same bytes.

## What the picture shows

- **Kim in Beijing.** Kim Jong Un ends his first state visit to China in
  15 years. Talks with Xi Jinping close the visit and the armoured train
  Taeyangho heads home.
- **Oil near $96.** Iran says tankers hit mines in the Strait of Hormuz,
  and Brent crude holds near $96 a barrel.
- **Buffett dies at 96.** Warren Buffett, the Oracle of Omaha, built
  Berkshire Hathaway over 60 years. The world pays tribute.
- **Prabowo's 1,935-ton harvest.** President Prabowo leads a garlic
  harvest in Sembalun, Lombok, and targets garlic self-sufficiency in
  2 to 3 years.
- **Also today.** Oxford names "slopaganda" its Word of the Year.
  Germany plans a 6.7 billion euro space defence package. India backs
  850 parliamentary seats and a women's quota. A magnitude 5.5 quake
  strikes off West Sumatra with no tsunami threat. Persib finishes its
  ACL Two group with a perfect record.

Reporting behind the picture: Reuters, AP, CNN, CSIS, the Wall Street
Journal, CNBC, Investor.id, and Indonesian national coverage of the
Lombok harvest.

## Run it

```
python3 main.py
```

Set `MAKEFUN_OUTPUT_DIR` to write somewhere other than `/output`.
