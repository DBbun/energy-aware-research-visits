"""Download recruiting studies with a recruiting site within 10 miles of downtown Boston.
Source: ClinicalTrials.gov API v2 (public records, official data service). Standard library only.
Run: python -I fetch_studies.py   (writes data/studies_raw.json.gz and data/run_info.json)"""
import datetime, gzip, json, sys, time, urllib.parse, urllib.request
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; D = HERE / "data"; D.mkdir(exist_ok=True)
API = "https://clinicaltrials.gov/api/v2/"
def get(path, **p):
    url = API + path + ("?" + urllib.parse.urlencode(p) if p else "")
    for a in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "find-a-way-to-take-part/0.1"}), timeout=90) as r:
                return json.load(r)
        except Exception as e:
            err = e; time.sleep(3)
    raise err
version = get("version")
studies, tok, total = [], None, None
while True:
    p = {
         "filter.geo": "distance(42.3555,-71.0605,10mi)", "filter.overallStatus": "RECRUITING", "pageSize": 200, "countTotal": "true"}
    if tok: p["pageToken"] = tok
    d = get("studies", **p)
    total = d.get("totalCount", total); studies += d["studies"]; tok = d.get("nextPageToken")
    print(len(studies), "of", total, flush=True)
    if not tok: break
    time.sleep(0.3)
with gzip.open(D / "studies_raw.json.gz", "wt", encoding="utf-8") as f: json.dump(studies, f)
(D / "run_info.json").write_text(json.dumps({"pulled": f"{datetime.datetime.now():%Y-%m-%d %H:%M}", "source": API, "api_version": version,
  "area": "10 miles around 42.3555,-71.0605 (downtown Boston)", "records": len(studies)}, indent=1), encoding="utf-8")
