"""Build data/statcounter-browser-share.csv (one row per month and browser) from the StatCounter download.

    python3 scripts/build_statcounter.py
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAJOR = {"Chrome", "Safari", "Edge", "Firefox", "IE"}
NAMES = {"IE": "Internet Explorer"}


def main():
    rows = list(csv.DictReader(open(ROOT / "archive" / "statcounter-browser-ww-monthly.csv", encoding="utf-8")))
    if not rows or not MAJOR <= set(rows[0]):
        raise SystemExit("unexpected columns")
    out = []
    for r in rows:
        total = sum(float(v) for k, v in r.items() if k != "Date")
        if abs(total - 100) > 0.5:
            raise SystemExit(f"{r['Date']} shares sum to {total}")
        for k, v in r.items():
            if k != "Date":
                out.append({"date": r["Date"], "browser": NAMES.get(k, k), "share_pct": float(v), "major": "true" if k in MAJOR else "false"})
    with open(ROOT / "data" / "statcounter-browser-share.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    print(len(rows), "months,", len(out), "rows")


if __name__ == "__main__":
    main()
