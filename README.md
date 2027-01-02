# Energy-Aware Research Visits

Free tools for study teams, so that people whose energy is the main limit (ME/CFS, Long COVID, persistent symptoms after Lyme, lung and heart disease, cancer fatigue, multiple sclerosis, dialysis and others) can take part in clinical research.

It is an independent project by Uri Kartoun, PhD (DBbun LLC, Cambridge, MA), entered in the NIH **Advancing the Inclusion of People with Disabilities in Clinical Research Challenge**. It is not funded or endorsed by NIH or any other federal source. Drafts for comment; each document is a tagged PDF with a Word version.

Archived on Zenodo: https://doi.org/10.5281/zenodo.24873491 (this DOI always points to the latest version).

## What's here

| File or folder | What it is |
|---|---|
| [`Visit_Protocol_DRAFT_v1.2.pdf`](Visit_Protocol_DRAFT_v1.2.pdf) ([Word](Visit_Protocol_DRAFT_v1.2.docx)) | Energy-Aware Research Visits: a protocol in six parts (designing the study, before, during and after each visit, people who are housebound or bedbound, what to count) |
| [`Access_Plan_Template_DRAFT_v1.2.pdf`](Access_Plan_Template_DRAFT_v1.2.pdf) ([Word](Access_Plan_Template_DRAFT_v1.2.docx)) | One-page Research Visit Access Plan, filled in with each participant at enrollment; asks what the person needs, not their diagnosis |
| [`access-plan-redcap-fhir/`](access-plan-redcap-fhir/) | The access plan v1.2 as a REDCap data dictionary and a FHIR R4 Questionnaire (FHIR is a health-data standard), so study teams can load it instead of retyping it |
| [`Route_Energy_Cost_2026-11.pdf`](Route_Energy_Cost_2026-11.pdf) ([Word](Route_Energy_Cost_2026-11.docx)) | Energy cost of the route to three Boston hospitals: distance, standing time, slopes (public elevation map vs walking app), weather and noise, from walks on November 23–24, 2026 |
| [`Personal_Arrival_Guide_Massachusetts_General_Hospital.pdf`](Personal_Arrival_Guide_Massachusetts_General_Hospital.pdf) ([Word](Personal_Arrival_Guide_Massachusetts_General_Hospital.docx)) | Example personal arrival guide for Massachusetts General Hospital: drafted by an AI tool, every fact checked against official pages and on foot |
| [`participant-burden-screen/`](participant-burden-screen/) ([two-page summary](participant-burden-screen/Participant_Burden_Screen_Summary_2026-12.pdf)) | Code and results: what registered ClinicalTrials.gov studies ask of participants (steps from home, exercise tests, rest breaks), with samples read in full |
| [`find-a-way-to-take-part/`](find-a-way-to-take-part/) ([open the page](https://dbbun.github.io/energy-aware-research-visits/find-a-way-to-take-part/)) | Draft web page for people looking for a study near Boston: click a body part, say what matters to you, and see what to ask the study team. Made from 2,504 public ClinicalTrials.gov records |

## Changes in v1.3.2 (2027-01-02)

- **Accessibility:** in the protocol, route report, arrival guide, burden screen summary and its notes, the document title is now tagged as the main heading and the sections as second-level headings, so a screen reader announces them in order.
- **New file name:** the arrival guide is now `Personal_Arrival_Guide_Massachusetts_General_Hospital.pdf` (it was `MGH_Arrival_Guide_v1.pdf`). Its text is unchanged.
- **Wording:** the protocol and the route report now say "waiting on platforms" for the 20 minutes spent waiting for trains.

## Changes in v1.3.1 (2027-01-01)

- **Burden screen summary (v1.1):** every file it names is now a link that downloads directly, and the two results notes are also available as one tagged PDF. Wording corrected: an AI model (Claude) read and coded the 58 sampled records; the earlier version said only "one reader". The results are unchanged.

## Changes in v1.3.0 (2026-12-25)

- **New: Find a way to take part,** a draft web page for comments. Of 2,504 studies recruiting within 10 miles of downtown Boston, a word search found 33 records that say you must be able to travel to the site or live near it, 2 that mention help with travel, and 1 that mentions a disability accommodation.

## Changes in v1.2.5 (2026-12-09)

- **Protocol 2.1:** take the participant's word for what they need. Not every disability is visible, and many people look well but cannot stand, wait or sit upright for long. Don't ask for proof or judge by appearance. Still four pages.

## Changes in v1.2.4 (2026-12-07)

- **Protocol 3.5:** let the participant bring their own air purifier to the visit room. Still four pages.

## Changes in v1.2.3 (2026-12-07)

- **Protocol 2.4:** if the participant reacts to scents, book a fragrance-free ride: no air freshener, and a driver who doesn't wear scent. Still four pages.

## Changes in v1.2.2 (2026-12-07)

- **Protocol 2.3:** send forms already filled in with what the team knows from screening, records or earlier visits, so the participant only checks and corrects them. People who are very ill may not have the energy to fill in forms from the start. Still four pages.

## Changes in v1.2 (2026-12-04)

After outside reviews of the entry, which found places where the documents were unclear or said more than the data showed, and conversations with people living with these conditions.

- **Protocol:** adds a loaned phone or tablet with a data plan for participants without phone, data or internet, so a remote step doesn't exclude them (1.2); consent and thinking tasks (section 1.11: consent over short calls with a plain summary sent ahead, memory and attention tests early in a visit or on another day; a plain statement of what signing does and doesn't mean: no legal rights waived, who is responsible if anyone is hurt during a home visit, who can see the data, not insurers or employers, and how the data are protected from legal requests); visit times outside working hours and, if wanted, a letter for an employer that doesn't name the condition (2.2); with permission, the team requests medical records directly instead of the participant collecting them (2.3); what to agree before an exercise test (1.5: when to stop, a check-in 24 to 48 hours later, a lighter option where the study allows); standing still as a cost, not rest (3.1); a restroom close to the visit room, with a private alternative offered without the person having to ask (3.8); asking at each check-in how the person is doing, since people may not show distress and symptoms of these conditions (withdrawal, poor sleep, pain, poor concentration) can hide it, and a safety plan, agreed before enrollment, for when a participant mentions distress or thoughts of suicide, with the 988 Suicide & Crisis Lifeline in the US (4.4); a fuller route in for people who are housebound or bedbound (5: mailed kits, home visits or blood draws, short contacts, written-only options, reports from a caregiver; exclusion only for a stated scientific or safety reason; when home doesn't suit a visit, another day or a place close by, plain packaging for kits, and the participant chooses how and how often to be contacted); and unanswered check-ins counted with crashes (6). Set at 9.5 pt to stay at four pages.
- **Access plan:** adds bridges, tunnels and highways to the route row, for people who drive. The REDCap and FHIR files follow; the FHIR file passed the official validator again.
- **Route report (v1.1):** standing time first, since standing still is not rest for many people with energy-limiting illness; effort figures labeled as the cost for a healthy walker; checked sources for the standing value (2024 Adult Compendium of Physical Activities) and for the accuracy of the walking equation (Weyand et al., 2021).
- **Burden screen:** a two-page plain-language summary (tagged PDF). Wording corrected: whether a recovery plan followed an exercise test was not coded; of the 8 records with an attendance rule, one names a single address; "hand-check" now reads "full-record check".

## Changes in v1.1 (2026-12-02)

The protocol adds people on dialysis (section 1.10) and how study payments can affect disability benefits (2.4), and corrects a source line (4.2): v1 said participants at FDA's Long COVID meeting asked for a check-in after each visit; the FDA report does not say that, so v1.1 says what it does say (participants asked trials to track post-exertional malaise). The access plan adds treatment days such as dialysis, recovery time, and a Reading row (instructions as pictures, audio or short step-by-step reminders). The route and arrival-guide files are unchanged in content; their web addresses are now described links, for screen readers.

## History

These files were first published on November 26, 2026, in the `energy-aware-visits/` folder of the Route to Research repository (https://github.com/DBbun/route-to-research-checklist), where earlier versions remain in the Git history and in its Zenodo archive (https://doi.org/10.5281/zenodo.24514955). They moved to this repository on December 3, 2026; updates happen here.

Related: getting to the research site (transit stop to front desk) is covered by the Route to Research checklist, a separate entry.

## AI disclosure

Drafted with Claude (claude-opus-5-5, Anthropic) and reviewed by the author. The arrival guide's first draft was made with GPT 6.2 Astra Max (OpenAI). The page "Find a way to take part" was built with Claude Opus 5.6 (claude-opus-5-6) and its drafts were reviewed by four AI tools, listed in its folder. Details are in each file.

## License

[CC BY 4.0](LICENSE). You may reuse and adapt these materials with credit. Suggested credit: "Energy-Aware Research Visits, Uri Kartoun / DBbun LLC, https://github.com/DBbun/energy-aware-research-visits"

## Contact

Uri Kartoun, PhD, DBbun LLC: uri.kartoun@dbbun.com · https://dbbun.com · ORCID [0000-0003-0988-8037](https://orcid.org/0000-0003-0988-8037)

Comments and corrections are welcome. Please open an issue or email.
