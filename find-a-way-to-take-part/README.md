# Find a way to take part (draft for comments)

A web page that helps a person find health research they could join near Boston: click a body part, say what matters to you (for example, a step from home, or trouble walking), and see what to ask the study team.

**Open the page:** https://dbbun.github.io/energy-aware-research-visits/find-a-way-to-take-part/

It is an experiment for one area. The same code could be run for another area by changing the point and the distance in `fetch_studies.py` and `area.py`; the lists of records read one by one (see below) would have to be made again.

## Source

Public records from [ClinicalTrials.gov](https://clinicaltrials.gov), copied on December 25, 2026: 2,504 studies listed as recruiting, with a recruiting site within 10 miles of downtown Boston. I sorted them, shortened some text and added labels; the official record is the one to trust, and it changes. The page is not part of ClinicalTrials.gov or NIH, and not medical advice.

## What a word search found in the 2,504 records

| The record mentions | Studies |
|---|---|
| At least one step from home, by phone or online | 387 |
| All or almost all of it from home | 13 |
| You must be able to travel to the site, or live near it | 33 |
| Help with travel | 2 |
| A disability accommodation (closed captions) | 1 |

ClinicalTrials.gov has no special place to list travel help or accommodations, so these numbers describe the records, not what a study team would do if asked.

## How it was checked

- Claude (an AI model) read the matched wording one by one for every label except English, memory or thinking, and the daily activity score, and removed wrong matches.
- On December 25, 2026, 30 records were checked against the current official records, also by Claude: [`CHECK_RESULTS_30.md`](CHECK_RESULTS_30.md). 19 of 20 labels were right, and the errors found were fixed. **No person has checked the records one by one.**
- `browser_test.py` passes in Chrome, Edge, Firefox and Safari's engine, and in simulated iPhones, an iPad and Android phones. The automatic accessibility check (axe-core 4.10.2) finds no violations. It has not yet been tried by a screen-reader user.

## Privacy

What a person chooses stays on their device. The page saves nothing and sends nothing to me. GitHub, which hosts the page, may record visits, as any web host does.

## Files

- `index.html`: the page, in one file; it also works without internet.
- `fetch_studies.py`, `area.py`: download the records. `rules.py`, `parts.py`, `build_data.py`, `template.html`: sort them and build the page.
- `data/studies.json`: the sorted records. The full download is not included, because it holds contact details of study staff.

To rebuild: `python -I fetch_studies.py`, then `python -I build_data.py`. The lists of record numbers in `rules.py` and `build_data.py` belong to the December 25, 2026 copy; after a new download, new matches must be read again.

## AI disclosure

Built with Claude Opus 5.6 (claude-opus-5-6, Anthropic). Drafts were reviewed by Gemini (Google; exact version not recorded), Grok 4.5 (xAI), OpenAI Codex, based on GPT-6, and Claude Opus 5.6.

My work here is under [CC BY 4.0](../LICENSE). The study records come from ClinicalTrials.gov and are not mine to license.
