# Fact check: browser-stats

Claims to check: the README lede, "What stands out" and caveats, the `description` and the views.

Rebuild from the archive: `python3 scripts/build_statcounter.py && git diff --stat data/` (must be unchanged).

Independent checks against `archive/statcounter-browser-ww-monthly.csv` (2009-01 to 2026-11): Chrome 69.6 in 2026-11, max 73.17 in 2025-10, first above IE in 2012-05 (29.15 vs 28.87), at least 60 every month since 2018-09 (minimum since 2020 62.48); Safari 16.24 in 2026-11, max 20.7 in 2023-05; IE 64.97 in 2009-01, 0.01 in 2026-11; Edge 5.02; Firefox 31.82 max in 2009-11, 2.48 in 2026-11. StatCounter FAQ: CC BY-SA 3.0; tracking code on more than 1 million sites.

Claims not in the data: the licences; the W3Schools developer skew (W3Schools' own note on its statistics page, and issue #5).
