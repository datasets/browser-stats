<a className="gh-badge" href="https://datahub.io/core/browser-stats"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

Chrome is used for about 70% of web browsing worldwide, and Internet Explorer, which had 65% in January 2009, has all but vanished. This dataset has monthly worldwide browser market share on all platforms since 2009 from StatCounter Global Stats, plus the older browser shares of visitors to the W3Schools web-developer site from 2002 to 2016.

## What stands out

- **Chrome dominates.** It passed Internet Explorer in May 2012, has had at least 60% since late 2018 and had 70% in November 2026.
- **Safari is a distant second,** at 16%; it peaked at 21% in May 2023.
- **Internet Explorer is gone.** It fell from 65% in January 2009 to 0.01%; its successor Edge has 5%, and Firefox, which had almost a third in 2009, has 2%.

## Data

- `data/statcounter-browser-share.csv`: StatCounter's worldwide monthly share of page views by browser, all platforms (desktop, mobile, tablet, console), January 2009 to last month, one row per month and browser.
- `data.csv`: browser shares of visitors to W3Schools, 2002-2016, every browser W3Schools recorded.
- `data-extant.csv`: the same for browsers still in use.

## Caveats

- **W3Schools is not the general web.** Its numbers come from W3Schools' own server logs, and its visitors are mostly web developers, who used Chrome and Firefox earlier and more than everyone else. Use the StatCounter series for general usage.
- **StatCounter measures page views,** from more than a million sites that run its tracking code (by its account), not people or devices.

## Source and licence

- StatCounter Global Stats, [Browser Market Share Worldwide](https://gs.statcounter.com/browser-market-share), monthly, all platforms, retrieved 19 December 2026 and archived in `archive/`. Licensed [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) by StatCounter: credit "StatCounter Global Stats" with a link, and share derived data alike.
- W3Schools, Browser Statistics (no longer published). No licence was stated; the original maintainers labelled it public domain (Open Data Commons PDDL). W3Schools' terms describe fair, non-commercial use.

Changes made here: the StatCounter table turned into one row per month and browser, with a flag for the five browsers in the chart.

## Upkeep

StatCounter series: living, updated monthly. A GitHub Actions workflow downloads the StatCounter table on the 3rd of each month, rebuilds `data/statcounter-browser-share.csv`, checks it with the DataPressr data gate and commits any change. W3Schools tables: frozen snapshot (2002-2016); `scripts/process.py` was the original scraper.
