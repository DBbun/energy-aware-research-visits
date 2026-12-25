"""Rules used to read each public record. A flag means "the record says this"; no flag means "the record doesn't say"."""
import re
I = re.I
HOME = re.compile(r"\b(remote(ly)?\b(?! (history|metasta\w*|infection|past|cerebellar|site|area|ischemic|control|zone|lesion|device|server|access))|virtual(ly)?\b(?! (realt\w*|realit\w*|hypoxi\w*|histolog\w*|planning|endoscop\w*|simulat\w*|biops\w*|bronch\w*|environment|human|patient|screening tumor))|(?<!published )(?<!advertisement )online\b(?! (or any|screening|database))|web-?based|internet-?(based|delivered)|tele-?health|tele-?medicine|tele-?rehabilitation|video (visit|call|conferenc)\w*|via zoom|over zoom|zoom (call|session|meeting|visit)s?|smart-?phone|mobile app\w*|phone app|(by|via|over the) (tele)?phone|(tele)?phone (calls?|visits?|interviews?|follow-?ups?)|home[- ]based|(?<!medical )home visits?|in[- ]home|at-home|telephone|text messag\w*|(study|mobile|phone|smartphone|\w+) app(?! ?lication)|(check|monitor|measur|complet|taken|done|perform|collect|administer|self-|inject|us(e|ing))\w*[^.;\n]{0,45} at home|no in[- ]person visits?|decentrali[sz]ed|mailed|by mail|webinars?|from home)\b", I)
# Clear wording about something a participant does away from the clinic; tried first, so the quote shown is the best one
HOME_CLEAR = re.compile(r"(\b(virtual|remote|telehealth|tele-?medicine|video|zoom|(tele)?phone|online|at-home|home)\b[- ]*(\w+ ){0,2}(visits?|sessions?|follow-?ups?|check-?ins?|appointments?|assessments?|interviews?|coaching|classes|surveys?|questionnaires?|calls?|program|intervention|training|monitoring|consent)\b|(visits?|sessions?|follow-?ups?|interviews?|surveys?|questionnaires?|assessments?|consent|intervention|therapy|treatment|program|delivered|conducted|completed|contacted)[^.;\n]{0,40}\b(remotely|virtually|online|via zoom|over zoom|by (tele)?phone|(via|over the) (tele)?phone|by telephone|via telehealth|over telehealth|by video|from home|at home|by mail|by email)\b|home[- ]based|no in[- ]person visits?)", I)
HOME_ALL = re.compile(r"(\b(no|without( any)?) (in[- ]person|on-?site|clinic|study) visits?|(fully|entirely|completely|100%) (remote\w*|virtual\w*|online|decentrali[sz]ed|at[- ]home)|(all|entire)( of the)?( study)? (visits?|procedures|activities|assessments|participation|study)[^.;\n]{0,40}(remote\w*|virtual\w*|online|from home|at home)|do(es)? not (need|have) to (visit|come|travel)|(no|not) (need|require\w*)[^.;\n]{0,20}(travel|in[- ]person)|decentrali[sz]ed)", I)
TEST = re.compile(r"\b(cardiopulmonary exercise test\w*|CPET|exercise (stress )?(test|challenge|tolerance test)\w*|treadmill|(cycle|bicycle) ergomet\w*|ergomet(er|ry)|(6|six)[- ]?min(ute)?s?[- ]walk\w*|(2|two)[- ]min(ute)?s?[- ]walk\w*|6MWT?D?|2MWT|walk(ing)? test|tilt[- ]table|lean test|active stand(ing)? test|orthostatic (challenge|test)|(sit|chair)[- ]to[- ]stand|chair (stand|rise)\w*|step test|maximal exercise|VO2 ?(max|peak)|peak VO2|timed up[- ]and[- ]go)\b", I)
FUNC = re.compile(r"(\bEDSS\b|bed-?bound|house-?bound|home-?bound|bedridden|non-?ambulatory|\bambulatory (status|without|with|patients?|participants?|adults?|individuals)|(must be|able to be|is|are|be|independently|currently|remain) ambulatory|\bambulate\b|ambulat(e|ion|ory) independent\w*|wheelchair[- ](bound|dependent)|\b(un|not )?able to (walk|stand)\b(?! because of paralysis)|(in)?ability to (walk|stand|ambulate)|walk(ing)? (independently|unaided|unassisted|without)|(limited|reduced|impaired) mobility|mobility (impair\w*|limitation\w*|disab\w*)|(6|six)[- ]?minute walk[^.\n]{0,60}\d+ ?m|barthel|modified rankin|(?<!-)\bmRS\b|(unable|inability) to (perform|complete|undergo) (the )?(exercise|walk\w*|physical))", I)
# A doctor's score of daily activity and self-care, used mostly in cancer studies. Kept apart from rules about walking.
PERF = re.compile(r"(\b(?-i:ECOG)\b|Eastern Cooperative|Karnofsky|\bKPS\b|Lansky|(Zubrod|WHO|World Health Organization)[^.\n]{0,25}performance|performance status)", I)
# Walking matches that are not a barrier: the study wants people with the disability, takes both groups, or the words mean something else (read one by one by Claude 2026-12-25)
FUNC_DROP = {"NCT0" + x for x in "4899102 2649985 7127978 7444476 7448610 7100990 7483255 5757141 5911568 4372615 7357428 3728166 5627440 6188741 6940037".split()}
# Other small columns, every quote read by Claude on 2026-12-25: wrong or not a barrier
DROP = {"test": "5257681 6023589 7746687 3480633 4634240 6188689", "see": "4802759 5646862 5894239 6502171 7226141 5757141", "hear": "6786104 5544266", "comp": "5533775 6885684 5786417 3868293 6147336 6896474", "device": "4678154 5701982"}
# "You must be able to travel to the site, or live near it": every match read one by one by Claude 2026-12-25
TRIP = re.compile(r"\b(transport(ation|ed)?|travel (to|for)|physically travel|drive to|travel to|live within|lives too far|resides?( within)?|residing|residence|driving distance|three-hour drive|miles of)\b", I)
TRIP_READ = {"NCT0" + x for x in "7412041 6623097 7831278 6511934 7776678 6940037 6387446 7005180 6523868 6202183 6868615 5740839 5327465 5706766 6923397 6552052 6949007 5486572 6632535 0912041 7082998 7325448 7173608 6848140 6040125 6727331 6026111 6138821 6190717 7228286 7787156 5356117 7227584".split()}
TRIP_NEAR = re.compile(r"[^.;\n]{0,80}\b(transport(ation|ed)?|travel to|drive to|able to travel|ability to travel|willing to travel|travel for|distance from|live within|miles of|within 100 miles|primary residence|three-hour drive)\b", I)
COG_OUT = re.compile(r"((MMSE|MoCA|Mini-?Mental|Montreal Cognitive)[^.\n]{0,60}(<|≤|below|less than|under)|intellectually disabled)", I)
ENG = re.compile(r"((speak|read|write|fluen|proficien|understand|communicat|comprehen|conversant|literate|literacy)\w*[^.;\n]{0,70}\bEnglish\b|\bEnglish\b[- ]*(language )?(speak\w*|fluen\w*|proficien\w*|literate|literacy|language|comprehension)|non-?English|consent[^.;\n]{0,25} in English)", I)
ENG_OR = re.compile(r"English[^.;\n]{0,25}\b(or|and/or|,)\s*(in )?(Spanish|Chinese|Mandarin|Haitian|Portuguese|French|another|other|the local|their native)|(Spanish|French|Portuguese|Chinese|Mandarin|Haitian Creole)[^.;\n]{0,20}\bor English|English(/| and |, )(Spanish)", I)
DEVICE = re.compile(r"((own|owns|access to|have|has|having|possess\w*|possession of|use of|using|with)\b[^.;\n]{0,45}\b(smart-?phone|smart phone|iphone|android|computer|internet|wi-?fi|tablet|laptop|cell ?phone|mobile phone|mobile device|mobile technology)\b(?! (and/)?or (a )?(tele)?phone| ?and/or (a )?telephone)|internet access|(inability|unable|ability|able) to use[^.;\n]{0,20}(smart-?phone|computer|tablet|device))", I)
COMP = re.compile(r"\b(study partner|(reliable|knowledgeable|adequate|willing|available|identified) (informant|caregiver|care partner|companion|study partner)|care ?giver(s)?[^.;\n]{0,50}(willing|able|available|accompany|attend|who can|must)|care[- ]partner|(have|has|availability of|identif\w+|with) (a|an|at least one)[^.;\n]{0,25}(informant|caregiver|care partner|companion|support person)|accompan(y|ied)[^.;\n]{0,40}(visits?|partner|caregiver|person|adult))", I)
COG = re.compile(r"\b(cognitive(ly)? (impair\w*|disab\w*|deficit\w*|dysfunction|disorder|problems?|illness|conditions?)|(inability|unable) to comprehend|down'?s? syndrome|impaired cognit\w*|intellectual(ly)? (disab\w*|impair\w*|developmental)|developmental(ly)? (disab\w*|delay\w*)|mental retardation|dementia|learning disab\w*)", I)
PAY = re.compile(r"((travel|transport\w*|parking|mileage|lodging|taxi|uber|lyft|ride[- ]?shar\w*)\b[^.;\n]{0,60}\b(reimburs\w*|compensat\w*|paid|stipend\w*|voucher\w*|provided|covered|assistance|support(ed)?|free of charge|at no cost)|(reimburs\w*|compensat\w*|pay|cover|provide|free|voucher\w*|assistance)\b[^.;\n]{0,50}\b(travel|transport(ation)?|parking|mileage|lodging|taxi|uber|lyft)\b)", I)
ACC = re.compile(r"(reasonable accommodation\w*|disability accommodation\w*|accommodations? (for|will be|are|can be|such as|to)\b|sign language|\bASL\b|\binterpreters?\b|wheelchair[- ]accessible|large[- ]print|braille|screen[- ]reader|rest breaks?|(breaks?|rest) (as needed|between (tests|sessions|assessments|tasks)))", I)

SENSE = re.compile(r"((?<!double[- ])(?<!single[- ])(?<!-)\b(legally blind|blind(ness)?|deaf(ness)?)\b(?!ed)(?![- ](to|study|trial|phase|control))|(visual(ly)?|vision|hearing|auditory|sensory)[^.;\n]{0,30}\b(impair\w*|loss|disab\w*|deficit\w*|problem\w*)|normal[^.;\n]{0,30}\b(vision|hearing|visual|sight)\b|(adequate|sufficient|intact)[^.;\n]{0,30}\b(vision|visual|hearing|auditory|sight)\b|vision less than|visual acuity[^.\n]{0,40}(20/\d+|or better|or worse)|colou?r vision)", I)
WHEEL = re.compile(r"(up in a wheelchair[^.\n]{0,40}will be considered ambulatory|wheelchair[- ]ambulatory|wheelchair bound because of paralysis)", I)
PAY_READ = {"NCT07199335", "NCT05124392"}  # read one by one by Claude on 2026-12-25
EYE_EAR = re.compile(r"(eye|vision|visual|retin|macul|glaucoma|blind|ocular|myopi|cornea|uveitis|hearing|deaf|tinnitus|cochlear|usher|ear\b|optic)", I)

# "From home" matches were all read one by one by Claude on 2026-12-25 (410 records). These had only wrong matches:
HOME_DROP = {"NCT0" + x for x in "6564233 4217603 3286335 3819933 6079216 7776678 7577219 7551921 6489548 6441760 6424327 7385027 7062965 5765500 7033494 6953726 4824066 3532399 5944692 7599228 7335289 7427043 2790983 7747129 6221852 7278492 6138821 6815991 6882356 5914766 7202000 7773168 5611242 5524428 6526195 4875702 4912531 5895383 7222085 0869817 5285345 6969105 6786104".split()}
# ... and these had better wording further down in the same record:
HOME_USE = {"NCT07087106": "follow up phone call within", "NCT04634994": "already been done over telephone", "NCT06581146": "can be done at home", "NCT05287711": "telephone monitoring sessions", "NCT06152575": "telephone contacts", "NCT06219863": "visit families at home", "NCT06866106": "weekly phone sessions", "NCT06896474": "survey over the telephone", "NCT06949007": "virtually attending", "NCT05665491": "smartphone delivered interpretation", "NCT06487247": "home-based transfusions", "NCT04940663": "through a smartphone app", "NCT06196008": "telephone-based coaching sessions", "NCT05784922": "via a text message"}
# A step from home written only in the eligibility rules (search of all remaining records, read one by one by Claude 2026-12-25)
HOME_ELIG = {"NCT0" + k: v for k, v in {"7848594": "research team in the home for study set-up", "6690060": "participate in remote sessions", "6202820": "do virtual visits", "7717658": "in-person or telehealth sessions", "6614322": "outcomes at home using a REDCap link", "6433011": "telephone follow-up visit", "5639933": "telehealth and in person", "5757141": "including telehealth visits", "4678154": "follow-up by phone or telemedicine", "7020533": "consent can be obtained remotely", "6817395": "testing via a virtual platform", "3851445": "interview by telephone or email", "4101669": "calls and electronic diary", "7911488": "questionnaires through the participant portal", "6115746": "can run Zoom", "7645924": "own personal, qualified smartphone", "7674654": "own personal, qualified smartphone", "6683092": "capable of receiving messages"}.items()}
# The record clearly says all or almost all of it is done from home (15 matches read one by one by Claude, 12 kept)
ALL_READ = {"NCT0" + x for x in "6958523 6891235 7701460 7775495 6678243 6988618 6988605 7326722 7232069 4706663 7513220 6999954".split()}
SEE = re.compile(r"(blind|vision|visual|sight)", I); HEAR = re.compile(r"(deaf|hearing|auditory)", I)

# Wording that looks like a match but describes staff systems, background or something else
HOME_NOT = re.compile(r"(random\w*|statistic\w*|staff|investigator\w*|clinicians?|providers?|training module|data ?base|EDC|central(ized)?|phase-dependent|closed-loop|calculator|publicly|regist(ry|er)|supplement|adjudicat\w*|physicians?|software|repository|recruit\w*|advertis\w*|never|dyspnea|teacher|mass mailing|call center|medical home|dissemination|majority of these)", I)
COG_IN = re.compile(r"((normal|intact|adequate|sufficient) cogniti\w+( \w+)?|cognitively (normal|intact|unimpaired|healthy)|(MMSE|MoCA|Mini-?Mental|Montreal Cognitive)[^.\n]{0,60}(>|≥|at least|greater|above|\d{2}))", I)
COMP_NOT = re.compile(r"(parents?\s*(/|or|and/or)|legal(ly)?\b|guardian|assent)", I)
DEV_NOT = re.compile(r"(and/or telephone|study will supplement|willing to receive|will be provided|provided by the study|or be provided|loan(ed|er)?)", I)
DEMENTIA = re.compile(r"(dementia|alzheimer|cognit|lewy|huntington|down syndrome|intellectual|developmental)", I)

def first(rx, t, bad=None, w=45):
    """First match whose close surroundings don't contain wording from `bad`."""
    for m in rx.finditer(t):
        if not (bad and bad.search(t[max(0, m.start() - w): m.end() + w])): return m

def snip(m, t, w=110):
    a, b = max(0, m.start() - w), min(len(t), m.end() + w)
    while a and t[a - 1].isalnum(): a -= 1          # don't cut a word in half
    while b < len(t) and t[b].isalnum(): b += 1
    s = " ".join(re.sub(r"\\(?=[<>*~\[\]&^=-])|(?<!\w)\*(?!\w)", " ", t[a:b]).split())
    return ("… " if a else "") + s + (" …" if b < len(t) else "")

def split(t):
    m = re.search(r"(key |main |general )?exclusion( criteria)?\s*(:|\n)", t, I) or re.search(r"exclusion criteria", t, I)
    return (t[:m.start()], t[m.end():]) if m else (t, "")

def text(ps):
    d = ps.get("descriptionModule", {}); a = ps.get("armsInterventionsModule", {}); o = ps.get("outcomesModule", {})
    out = [ps["identificationModule"].get("officialTitle", ""), d.get("briefSummary", ""), d.get("detailedDescription", "")]
    for g in a.get("armGroups", []): out += [g.get("label", ""), g.get("description", "")]
    for g in a.get("interventions", []): out += [g.get("name", ""), g.get("description", "")]
    for k in ("primaryOutcomes", "secondaryOutcomes", "otherOutcomes"):
        for g in o.get(k, []): out += [g.get("measure", ""), g.get("description", "")]
    return "\n".join(x for x in out if x)

def flags(ps):
    body = text(ps); elig = ps.get("eligibilityModule", {}).get("eligibilityCriteria", "") or ""
    inc, exc = split(elig); f = {}
    def put(k, m, src):
        if m and k not in f: f[k] = snip(m, src)
    conds = " ".join(ps.get("conditionsModule", {}).get("conditions", [])) + " " + ps["identificationModule"].get("briefTitle", "")
    n = ps["identificationModule"]["nctId"]
    if n in ALL_READ: put("all", first(HOME_ALL, body, HOME_NOT), body)
    if n in HOME_USE: put("home", re.search(re.escape(HOME_USE[n]), body, I), body)
    if n not in HOME_DROP: put("home", first(HOME_CLEAR, body, HOME_NOT), body); put("home", first(HOME, body, HOME_NOT), body)
    if n in HOME_ELIG: put("home", re.search(re.escape(HOME_ELIG[n]), elig, I), elig)
    if "all" in f and "home" not in f: f["home"] = f["all"]
    put("test", first(TEST, body), body); put("test", first(TEST, inc), inc); 
    if n not in FUNC_DROP: put("func", first(FUNC, elig), elig)
    put("func", re.search(r"need more than minimum assistance to perform", elig, I), elig)
    put("perf", first(PERF, elig, re.compile("improvement of performance", I)), elig)
    if n in TRIP_READ: put("trip", TRIP_NEAR.search(elig), elig)
    if not ENG_OR.search(elig) and not re.search(r"English[^.;\n]{0,110}interpreter", elig, I): put("eng", ENG.search(elig), elig)
    put("device", first(DEVICE, elig, DEV_NOT), elig)
    put("comp", first(COMP, inc, COMP_NOT, 60), inc)
    if not DEMENTIA.search(conds): put("cog", first(COG, exc, re.compile("potential cognitive", I)), exc); put("cog", COG_IN.search(inc), inc); put("cog", COG_OUT.search(elig), elig)
    put("cog", re.search("intellectually disabled", elig, I), elig)
    if not EYE_EAR.search(conds):
        bad = re.compile(r"(double|triple|placebo|masked|adverse|unblind|toxicit|characterist|typically|ischemi|platinum|related|fetus)", I)
        for m in SENSE.finditer(elig):
            if bad.search(elig[max(0, m.start() - 30): m.end() + 30]) or re.search(r"colou?r[- ]?$", elig[max(0, m.start() - 7): m.start()], I) or re.match(r"colou?r", m.group(0), I): continue
            if re.search(r"will not be considered", elig[m.end(): m.end() + 120], I): continue
            if re.search(r"(except|excluding|alopecia|mitochondrial)[^.;\n]{0,60}$", elig[max(0, m.start() - 90): m.start()], I): continue  # hearing loss is allowed
            near = elig[max(0, m.start() - 12): m.end() + 25]
            if SEE.search(near): put("see", m, elig)
            if HEAR.search(near): put("hear", m, elig)
    put("pay", PAY.search(body + "\n" + elig), body + "\n" + elig); put("acc", ACC.search(body + "\n" + elig), body + "\n" + elig)
    m = WHEEL.search(elig)
    if m and ("func" in f or "perf" in f): f["wheel"] = snip(m, elig)
    # "acc" and "pay" were read one by one: almost every match is a language interpreter, a scan name or something else.
    if "pay" in f and ps["identificationModule"]["nctId"] not in PAY_READ: del f["pay"]
    f.pop("acc", None)
    if n == "NCT06786104": put("acc", re.search("hearing impaired is not an exclusion as the videos are closed captioned", elig), elig)  # the only one in 2,504 (wider search repeated 2026-12-25)
    for k, ids in DROP.items():
        if n[4:] in ids.split(): f.pop(k, None)
    return f
