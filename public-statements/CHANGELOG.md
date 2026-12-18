# Changelog

## v1 (2026-12-18)

First release. All files in this repository are version 1.

### Sources (`docs/collection_v1.md`)
- Collected statements by Chief Bob Day, PPA President Aaron Schmautz, prior chiefs, PPB and BOEC staff and spokespeople, PPA presidents, and elected officials, with date, forum, primary or secondary label, paraphrase, and URL.
- Corrections made during collection:
  - A statement attributed to Schmautz in a 2021 OPB audit article was removed, because the retrieved text contains no Schmautz statement.
  - A staffing dashboard URL was removed, because the URL was guessed and not captured.
  - The council item A1-council was dated 2025 (item 2025-102, March 25, 2025), not December 2026.
- Council record for December 15, 2026 added: the committee agenda, Document 2026-454 ("Portland Police response times and staffing") and Document 2026-455 ("Restorative justice update"), and a slide summary of the presentation PDF.
- Open-data references were removed at the project owner's request.

### Coded table (`data/statements_coded_v1.csv`, 92 rows)
- One row per reason. Rows with no reasoning or remedy in the source are excluded (see METHODOLOGY section 3).
- Fields: Category, ID, Date, Speaker, Primary_Secondary, Reasoning, Remedy_proposed, Remedy_basis, Predicted_effect, Effect_basis, Link_type, Staff_shortage, Policy, Content, Source_ref.
- Coding decisions, the reasoning and remedy groupings, and the implied-remedy rule are recorded in METHODOLOGY section 5 to 7.
- Counts: Staff_shortage TRUE 26, Policy TRUE 11, Predicted_effect Improve 12, Remedy_basis Implied 22.
- A re-evaluation of rows with no remedy added 11 implied remedies, marked Implied in Remedy_basis.

### Derived outputs
- `data/statements_coded_v1.xlsx` and `data/timeline_sorted.csv`, and `outputs/timeline.svg`, all generated from the CSV by the scripts in `scripts/`.

## Open items
1. **December 15, 2026 council record.** Verify the presentation PDF wording and the Schmautz and Zimmerman statements (B1, E1) against the record. Closed captions and minutes were not posted at collection; check efiles.
2. **Schmautz speaker boundary (B1-2).** The KATU snippet does not clearly say which speaker made the staffing-crisis statement.
3. **Full text.** Verify the summaries for KATU (A1, B1), OPB (A2), City Cast (A8), the Lovell August 5, 2020 transcript (C2a), the Lovell May 4, 2023 memo (C2g), the BOEC August 2020 memo (D3c), and the June 2026 city report (F2).
4. **Turner, summer 2020 (D4c-1).** Forum repost; find the primary source or drop the row.
5. **Mayor's five-minute claim (E4-1).** Unverified; kept with that label.
6. **Outlaw 2018 annual report (C1b).** Not searched for response or staffing language.
7. **O'Dea end date.** Sources conflict (March 27 or June 27, 2016). Not used in the coded table.
8. **Implied remedies.** Decide whether the 22 Implied rows stay in analysis or are filtered out.
9. **Dispatch-process rows (A9-1, F1-1, F3-2).** Grouped under Prioritization; decide whether to split them.
10. **v1 section K.** The "pull council recording and minutes" item is partly done (section I); update it when the closed captions are found.
11. **Small recent sample.** Any comparison of periods needs more 2026 statements before it supports a conclusion.
