"""Download StatCounter Global Stats' worldwide monthly browser market share (all platforms: desktop, mobile, tablet
and console), January 2009 to the last complete month, into archive/statcounter-browser-ww-monthly.csv.

    python3 scripts/fetch_statcounter.py
"""
import datetime, pathlib, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main():
    today = datetime.date.today()
    last = (today.replace(day=1) - datetime.timedelta(days=1))
    q = {
        "device": "Desktop & Mobile & Tablet & Console", "device_hidden": "desktop+mobile+tablet+console", "multi-device": "true",
        "statType_hidden": "browser", "region_hidden": "ww", "granularity": "monthly", "statType": "Browser", "region": "Worldwide",
        "fromInt": "200901", "toInt": last.strftime("%Y%m"), "fromMonthYear": "2009-01", "toMonthYear": last.strftime("%Y-%m"), "csv": "1",
    }
    url = "https://gs.statcounter.com/chart.php?" + urllib.parse.urlencode(q)
    req = urllib.request.Request(url, headers={"User-Agent": "datahub.io data bot"})
    with urllib.request.urlopen(req, timeout=120) as r:
        body = r.read()
    if not body.startswith(b'"Date","Chrome"') or last.strftime("%Y-%m").encode() not in body:
        raise SystemExit("unexpected StatCounter response")
    (ROOT / "archive" / "statcounter-browser-ww-monthly.csv").write_bytes(body)


if __name__ == "__main__":
    main()
