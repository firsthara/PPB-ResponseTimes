# Methodology

## 1. Question

What do officials and the police union say causes variation in Portland police response times, and what do they propose or predict would change response times? The project measures stated beliefs. It does not test them.

## 2. Sources

Sources are public statements and documents: news reports of interviews and press conferences, broadcast transcripts, official releases and reports, council records (efiles and portland.gov agendas), policy documents, and a small number of memos reported by the press.

Each source is listed in `docs/collection_v1.md` with:
- the date (exact, approximate, or unknown, labelled in the entry);
- the forum;
- a Primary or Secondary label (Primary = the speaker's own words, document, or transcript; Secondary = a news or analytical report of them);
- a paraphrase of the statement, with short quotations only where the wording matters;
- the URL.

Advocacy, partisan, and think-tank sources are flagged in the document. Partisan-venue sources are flagged where they are used.

## 3. Inclusion

A statement enters the coded table if it gives at least one reason for response-time variation, or it proposes or predicts a change to response times.

Excluded from the coded table:
- statements with no reason or remedy for response times (for example, B4, D4b, D4d, and the mayor's 2022 rebuke, C2e);
- entries whose full text could not be retrieved and whose summary gives no reason (B6, C1b);
- entries that are a duplicate of another entry (D4e repeats B1);
- entries that are not about response times (D3d, the audit of 911 answer times);
- entries with no content retrieved (C3, E5);
- Manhattan Institute and Portland for All: advocacy material with no reasoning retrieved.

## 4. Unit of analysis

- **Statement:** one source item in the collection document (for example, A2 is one OPB interview).
- **Row:** one reason within a statement. A statement with three reasons gives three rows. The ID records the statement (e.g. A2-1, A2-2, A2-3, A2-4), so rows can be grouped back into statements by dropping the final number.

## 5. Coding

Each row is coded on the fields below. Full allowed values are in `data/statements_coded_v1.xlsx`, Codebook sheet.

| Field | Rule |
|---|---|
| Reasoning | The cause the speaker cites, reduced to one of 10 groups (see section 6). |
| Category | Top-level group of the Reasoning value (see section 6). |
| Staff_shortage | TRUE if the source cites too few officers or staff, or cuts that reduce them. Otherwise FALSE. |
| Policy | TRUE if the source cites a policy, directive, program, or deployment change. A policy that is only described (not changed) is FALSE. |
| Remedy_proposed | The change the speaker proposes, or that follows directly from the cause they name. One of seven values (section 7). |
| Remedy_basis | Stated if the speaker names the remedy; Implied if the coder infers it from the cause; None if there is no remedy. |
| Predicted_effect | Improve if the speaker says the remedy or change would shorten response times, or would reduce workload in a way that is described as improving response; otherwise Not stated. |
| Effect_basis | Stated, Implied, Claimed (unverified), or None. Claimed (unverified) is used where the claim comes from a source we could not confirm. |
| Link_type | Explicit if the statement links the cause to response times; Implied if two factors are named together without a stated link; None if no link is made. |
| Content | Paraphrase of the statement. |
| Source_ref | The section of `docs/collection_v1.md` where the source is listed. |

### Coding decisions that affect results

- **Staff_shortage** includes cuts. A budget cut that the speaker says reduces staff or support officers is coded TRUE. The rule matches the intent of the Staffing measure; a budget cut that is described only as a funding problem is FALSE.
- **Implied remedies from a staffing cause.** Where the cause is staffing and no remedy is named, the coder records "Hire or fill staff" with Remedy_basis = Implied. This rule added 11 rows in the re-evaluation step (see CHANGELOG). Filter Remedy_basis = Implied to exclude these.
- **Remedy merges.** Two remedies that answer the same question were merged so that comparisons are not split by wording: Protect funding into Hire or fill staff; Expand training into Change deployment or focus; Adopt technology into Improve communication, data, or technology; Unspecified change into None stated.
- **Predicted_effect** is coded Improve only where the speaker or the document says the change reduces response time, or reduces the load that causes slow responses. Descriptions of current conditions are Not stated.

## 6. Reasoning groups

Reasoning was reduced from 29 labels to 10 in one pass, merging labels that name the same kind of cause.

| Reasoning | Contains | Category |
|---|---|---|
| Staffing | Staffing, Training, Reserves, Resources | Resource availability |
| Funding | Funding | Resource availability |
| Demand | Demand, Mix, Workload, Backlog, Complexity, Unhoused | Other |
| Prioritization | Priorities, Dispatch, Cancellation | Operational change |
| Diversion | Diversion | Operational change |
| Tactics | Tactics, Deployment | Operational change |
| Technology | Technology, Reporting | Operational change |
| Incident | Violence, Protests, Incident, Pandemic, Crisis | Acute event |
| Geography | Geography | Other |
| Narrative | Trust, Blame, Sentiment, Review | Other |

Category definitions:
- **Acute event:** a specific incident, protest, or emergency that the speaker says affected response.
- **Resource availability:** the number of officers, the money, or the units available.
- **Operational change:** how calls are ranked, routed, or handled, or what tactics are used.
- **Other:** call demand and mix, geography, and attributions that do not fit the three above.

Prioritization includes the dispatch-process rows (A9-1, F1-1, F3-2) by decision. They could be split into a separate Dispatch group if that distinction matters for a later analysis.

## 7. Remedy groups

| Remedy_proposed | Meaning |
|---|---|
| None stated | No remedy is named or implied. |
| Hire or fill staff | Add officers or staff, fill vacancies, reduce attrition, or restore funding that supports staff. |
| Divert call types | Send some calls to another responder (PSR, community teams) or reroute call types. |
| Change deployment or focus | Change where or when officers are placed, or what they focus on. Includes expanding training. |
| Improve communication, data, or technology | Better reporting, data collection, trust-building, or new technology. |
| Change dispatch or triage rules | Change how calls are ranked, cleared, or dispatched. |
| Expand online reporting | Move non-emergency reports online. |

## 8. Validation performed

- Row count and flags were checked against the CSV after each change. Each change was made by a script that also printed the counts.
- The staffing re-evaluation pass reviewed every row coded None stated and recorded each added remedy with its basis.
- The Reasoning merge was applied by mapping table, and the category of every row was rechecked; one row (A2-2) was corrected to match its group.
- The workbook and timeline are regenerated from the CSV by the scripts, so they cannot drift from it.

Not performed:
- independent second coder; all coding is by one coder;
- inter-rater agreement;
- checks against verbatim full text for most sources (see section 9).

## 9. Limitations

- **Paraphrase, not transcript.** Most statements are paraphrased from news reports or from fetch-tool summaries. The fetch tool returned summaries for the KATU, OPB, and Rev pages. Verbatim wording has not been checked for those items.
- **Council presentation.** The Dec 15, 2026 PDF was read through a summary tool. Slide wording should be checked against the PDF itself before any slide is quoted.
- **Secondary sources.** Many rows are Secondary. Their accuracy depends on the reporter.
- **Dates.** Dates are as stated in each source. Ten rows are undated. Several 2026 dates are approximate.
- **Unverified claims.** E4-1 (the mayor's five-minute claim) and D4c-1 (Turner, forum repost) are retained with that label and are not evaluated.
- **Coding is interpretive.** Link_type, Predicted_effect, and the implied remedies are the coder's reading. The Remedy_basis column makes this visible.
- **Sample.** About 53 statements over nine years, with uneven coverage. Recent statements are mostly from 2026 and come from a different mix of source types (council and city documents) than earlier ones (news interviews). Compare periods with that in mind.
- **Speaker boundary.** Some quotations in news reports do not make clear which speaker is quoted (see B1-2).

## 10. Reproducibility

1. Start from `docs/collection_v1.md` for sources.
2. The coded table is `data/statements_coded_v1.csv`. Each change to it is listed in `CHANGELOG.md`.
3. Run `scripts/build_timeline.py` and `scripts/build_workbook.py` to regenerate the derived outputs.
