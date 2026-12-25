"""Turn the public records into the small data file the page uses. Run: python -I build_data.py"""
import collections, gzip, json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from area import near
from rules import flags
from parts import PARTS, parts
sys.stdout.reconfigure(encoding="utf-8")
S = json.load(gzip.open(HERE / "data/studies_raw.json.gz", "rt", encoding="utf-8"))
I = re.I
# (plain name, MeSH headings, words for records without headings). First match wins.
GROUPS = [
 ("Cancer", {"Neoplasms"}, r"cancer|tumou?r|carcinom|lymphom|leuk[ae]mi|myelom|sarcom|glio|melanom|oncolog|metasta|malignan"),
 ("Eyes and ears", {"Eye Diseases", "Ear Diseases", "Hearing Disorders"}, r"\beye|\bear\b|eustachian|cornea|kerato|strabism|uveit|ocular|optic neuropath|photophob|vision|retin|macul|glaucom|myopi|hearing|deaf|tinnitus|cochlear"),
 ("Mental health", {"Mental Disorders"}, r"ptsd|post-?traumatic stress|obsessive|\bocd\b|bipolar|eating disorder|food intake|anorexia|addict|tourette|depress|anxiet|stress|psych|schizo|autis|adhd|substance|opioid use|alcohol|smok|tobacco|suicid|mental|resilien|mindful|emotion"),
 ("Brain, nerves and pain", {"Nervous System Diseases"}, r"stroke|alzheim|parkinson|dementia|epilep|multiple sclerosis|\bals\b|neuro|brain|migraine|cognit|pain|sleep|insomn|spinal|ataxia|dystroph|(?<!cardio)myopath|subdural|dystoni|conscious|encephal|language disorder|synuclein|rett\b|delirium"),
 ("Heart and blood vessels", {"Cardiovascular Diseases"}, r"heart|cardi|hypertens|arter|vascul|atrial|thromb|embol|blood pressure"),
 ("Lungs and breathing", {"Respiratory Tract Diseases"}, r"lung|pulmon|asthma|copd|respir|cystic fibrosis|cough|ventilat"),
 ("Kidneys, bladder and pregnancy", {"Urogenital Diseases", "Pregnancy Complications", "Female Urogenital Diseases and Pregnancy Complications"}, r"kidney|renal|nephr|vagin|endometrio|menstru|dialysis|urin|bladder|pregnan|birth|postpartum|contracept|matern|fertil|labor|menopaus|preterm"),
 ("Digestion and liver", {"Digestive System Diseases"}, r"liver|hepat|bowel|crohn|colitis|gastr|pancrea|celiac|esophag|colon"),
 ("Diabetes, weight and hormones", {"Nutritional and Metabolic Diseases", "Endocrine System Diseases", "Overweight"}, r"graves|hypogonad|diabet|obes|weight|insulin|thyroid|metabol|nutrition|hormone|glucose|diet"),
 ("Blood", {"Hemic and Lymphatic Diseases", "Hematologic Diseases"}, r"sickle|thrombocytop|neutropen|an[ae]mia|h[ae]moph|thalass|bleed|transfus|stem cell"),
 ("Skin, joints and immune system", {"Skin and Connective Tissue Diseases", "Immune System Diseases", "Skin Diseases"}, r"skin|cutaneous|dermat|\bgout|psoria|eczema|lupus|arthrit|allerg|immun|scleroderma|transplant"),
 ("Muscles, bones and injuries", {"Musculoskeletal Diseases", "Wounds and Injuries"}, r"fractur|bone|muscl|joint|knee|hip\b|shoulder|spine|osteo|injur|trauma|amput|surg|tend|frail|fall"),
 ("Infections and Long COVID", {"Infections", "Virus Diseases", "Bacterial Infections and Mycoses"}, r"infect|covid|hiv|influenza|virus|vaccin|sepsis|lyme|malaria|tubercul"),
 ("Other, and healthy volunteers", set(), r""),
]
ROW_READ = {"NCT06915662": "Muscles, bones and injuries", "NCT06538376": "Lungs and breathing", "NCT07645729": "Muscles, bones and injuries", "NCT07221851": "Diabetes, weight and hormones", "NCT01694940": "Brain, nerves and pain", "NCT05196984": "Brain, nerves and pain"}
# Places written in the record that say it is done from home (read one by one by Claude)
PLACE_HOME = {"NCT07092059": "all", "NCT07701460": "all", "NCT07775495": "all", "NCT05486793": "home", "NCT06605378": "home", "NCT06976697": "home", "NCT07280065": "home"}
TOPICS = [
 ("Long COVID, ME/CFS, Lyme or POTS", r"long[- ]covid|post[- ]acute (covid|sequelae)|post[- ]covid|\bpasc\b|chronic fatigue syndrome|myalgic enceph|\blyme\b|\bPOTS\b|postural orthostatic"),
 ("Multiple sclerosis", r"multiple sclerosis"), ("Spinal cord injury", r"spinal cord injur|paraplegi|tetraplegi|quadriplegi"),
 ("Stroke", r"\bstroke"), ("Parkinson's disease", r"parkinson"), ("ALS", r"amyotrophic|\bALS\b|motor neuron"),
 ("Muscle and nerve conditions", r"muscular dystroph|spinal muscular atroph|myasthen|neuropath|charcot|myopath|friedreich|ataxia"),
 ("Cerebral palsy or spasticity", r"cerebral palsy|spastic"), ("Autism", r"\bautis"),
 ("Down syndrome or intellectual disability", r"down syndrome|trisomy 21|intellectual disab|fragile x|rett\b|angelman|developmental disab"),
 ("Alzheimer's or other dementia", r"alzheimer|dementia|mild cognitive"), ("Epilepsy", r"epilep|seizure"),
 ("Brain injury", r"brain injur|concussion"), ("Vision loss", r"blind|low vision|macular degen|retinitis|glaucoma|geographic atrophy|vision (loss|impair)|inherited retinal|stargardt"),
 ("Hearing loss or tinnitus", r"hearing|deaf|tinnitus|cochlear"), ("Limb loss", r"amput|limb loss|prosthe(sis|tic) (limb|leg|arm|hand)"),
 ("Arthritis or osteoporosis", r"arthrit|osteopor"), ("Chronic pain or fibromyalgia", r"chronic pain|fibromyalg|low back pain|neuropathic pain|chronic low back|migraine"),
 ("COPD or other chronic lung disease", r"\bcopd\b|chronic obstructive|pulmonary fibrosis|pulmonary hypertens|pulmonary arterial hypertens|interstitial lung"),
 ("Heart failure", r"heart failure|cardiomyopath"), ("Kidney failure", r"kidney failure|dialysis|end[- ]stage (renal|kidney)|chronic kidney"),
 ("Sickle cell disease", r"sickle"), ("Depression, bipolar or schizophrenia", r"depress|bipolar|schizo|psychosis"),
]
def years(a, lo=True):
    if not a: return None
    n, u = a.split()[:2]; n = float(n); u = u.lower()
    return round(n if u.startswith("year") else n / 12 if u.startswith("month") else n / 52 if u.startswith("week") else n / 365, 2)
rows, cnt = [], collections.Counter()
for s in S:
    L = near(s)
    if not L: continue
    ps = s["protocolSection"]; idm = ps["identificationModule"]; el = ps.get("eligibilityModule", {}); cm = ps.get("conditionsModule", {})
    b = s["derivedSection"].get("conditionBrowseModule", {})
    mesh = {x["term"] for x in b.get("ancestors", []) + b.get("meshes", [])}
    title = idm.get("briefTitle", ""); conds = cm.get("conditions", []); words = " ; ".join([title] + conds)
    g = next((i for i, (_, m, _) in enumerate(GROUPS) if m & mesh), None)
    own = lambda i: GROUPS[i][2] and re.search(GROUPS[i][2], words, I)
    if g is not None and not own(g):  # the first heading is only a side topic (e.g. Alzheimer's under mental disorders): use one the title or conditions name
        g = next((i for i, (_, m, _) in enumerate(GROUPS) if m & mesh and own(i)), g)
    if g is None: g = next((i for i, (_, _, w) in enumerate(GROUPS) if re.search(w, words, I)), len(GROUPS) - 1)
    # These have an odd main heading in the source (Long COVID under lungs or mental health, HIV under urinary)
    if re.search(TOPICS[0][1], words, I) or re.search(r"\bhiv\b", words, I): g = [x[0] for x in GROUPS].index("Infections and Long COVID")
    if idm["nctId"] in ROW_READ: g = [x[0] for x in GROUPS].index(ROW_READ[idm["nctId"]])
    f = flags(ps)
    if idm["nctId"] in PLACE_HOME:
        w = next(l["facility"] for l in L if re.search("remote|home|virtual", l.get("facility", ""), I)); f.setdefault("home", w)
        if PLACE_HOME[idm["nctId"]] == "all": f.setdefault("all", w)
    cnt.update(f.keys())
    tp = [i for i, (_, w) in enumerate(TOPICS) if re.search(w, words + " ; " + " ; ".join(cm.get("keywords", [])), I if not w.startswith("amyo") else 0) or (w.startswith("amyo") and re.search("amyotrophic|motor neuron", words, I))]
    rows.append({"id": idm["nctId"], "t": title, "c": conds[:6], "g": g, "p": tp, "z": parts(title, conds, mesh), "f": f,
      "s": sorted({l.get("facility", "").strip() + ("" if l.get("city") in l.get("facility", "") else ", " + l.get("city", "")) for l in L})[:6],
      "lo": years(el.get("minimumAge")), "hi": years(el.get("maximumAge")), "x": {"FEMALE": "F", "MALE": "M"}.get(el.get("sex"), ""),
      "h": 1 if el.get("healthyVolunteers") else 0, "k": "treat" if ps["designModule"].get("studyType") == "INTERVENTIONAL" else "watch",
      "b": " ".join(re.sub(r"[\\*]", "", ps.get("descriptionModule", {}).get("briefSummary", "")).split())})
for r in rows:
    if len(r["b"]) > 420: r["b"] = r["b"][:420].rsplit(" ", 1)[0] + " …"
rows.sort(key=lambda r: (r["g"], r["id"]))
info = json.loads((HERE / "data/run_info.json").read_text(encoding="utf-8"))
out = {"date": info["pulled"][:10], "groups": [g[0] for g in GROUPS], "topics": [t[0] for t in TOPICS], "parts": [[p[0], p[1]] for p in PARTS], "studies": rows}
js = json.dumps(out, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
(HERE / "data/studies.json").write_text(js, encoding="utf-8")
html = (HERE / "template.html").read_text(encoding="utf-8").replace("/*DATA*/null", js)
(HERE / "index.html").write_text(html, encoding="utf-8")
print(len(rows), "studies,", round(len(html) / 1e6, 2), "MB"); print(cnt)
gc = collections.Counter(r["g"] for r in rows); print([(GROUPS[i][0], n) for i, n in gc.most_common()])
tc = collections.Counter(i for r in rows for i in r["p"]); print([(TOPICS[i][0], n) for i, n in tc.most_common()], "any topic:", sum(bool(r["p"]) for r in rows))

pc = collections.Counter(i for r in rows for i in r["z"]); print([(PARTS[i][0], pc[i]) for i in range(len(PARTS))], "no part:", sum(not r["z"] for r in rows), "healthy ok:", sum(r["h"] for r in rows))
