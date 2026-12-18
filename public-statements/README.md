# Portland Police Response Times: Statements and Reasoning

A research corpus of public statements by Portland officials, police leaders, and the police union about why police response times vary. The project records what officials say the causes are and what they propose or predict would change response times. It does not evaluate whether any statement is true, and it does not analyze call data.

Status as of 2026-12-18: collection and coding are complete for the first pass. Several full-text verifications are still open (see `CHANGELOG.md`, "Open items").

## Contents

| Path | What it is |
|---|---|
| `docs/collection_v1.md` | Source document. Every statement with date, speaker, forum, primary or secondary label, paraphrase, and URL. Section letters are the IDs used in the data. |
| `data/statements_coded_v1.csv` | Coded table, one row per reason. This is the canonical data file. |
| `data/statements_coded_v1.xlsx` | Same data in Excel, with a Codebook sheet and a Summary sheet. Generated from the CSV. |
| `data/timeline_sorted.csv` | The coded rows sorted by year. Generated from the CSV. |
| `outputs/timeline.svg` | Timeline chart: one lane per reasoning group, dots by year coloured by proposed remedy. Generated from the CSV. |
| `scripts/build_workbook.py` | Rebuilds the Excel workbook from the CSV. |
| `scripts/build_timeline.py` | Rebuilds the timeline SVG and sorted CSV from the CSV. |
| `METHODOLOGY.md` | Inclusion rules, coding rules, column definitions, and limitations. |
| `CHANGELOG.md` | Audit trail: every version, every coding change, every correction, and open items. |

## Reproducing the outputs

Requires Python 3 and `openpyxl` (`pip install openpyxl`).

```bash
python3 scripts/build_timeline.py
python3 scripts/build_workbook.py
```

Both scripts read only `data/statements_coded_v1.csv` and write to `data/` and `outputs/`. Re-running them on the same CSV gives the same outputs. The CSV is the single source of truth; do not edit the generated files by hand.

## Current counts

- 92 coded rows drawn from about 53 statements (some statements give more than one reason and are split into rows).
- 10 reasoning groups in 4 categories: Acute event (10), Resource availability (27), Operational change (29), Other (26).
- Staff_shortage TRUE on 26 rows; Policy TRUE on 11 rows.
- Proposed remedies: None stated (46), Hire or fill staff (22), Divert call types (7), Change deployment or focus (8), Improve communication, data, or technology (4), Change dispatch or triage rules (3), Expand online reporting (2).
- Predicted effect: Improve on 12 rows, Not stated on 80.

## Scope

- Period: 2018 to December 2026, with the 2015 to 2019 baseline limited to the chiefs' statements found so far.
- Speakers: Chief Bob Day, PPA President Aaron Schmautz, prior chiefs, PPB and BOEC staff and spokespeople, PPA presidents, and elected officials and the mayor on the record about response times.
- Excluded: the open-data calls dataset, and any judgment of whether a statement is true.

## Citing this work

Cite the row `ID` together with the section in `docs/collection_v1.md`, and check the date and primary/secondary label in the row. Most statements are paraphrased. The few quotations are short phrases.
