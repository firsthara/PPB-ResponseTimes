"""Build the Excel workbook and print summary counts for the README.

Reads:  data/statements_coded_v1.csv
Writes: data/statements_coded_v1.xlsx with sheets
        - Statements (all rows, filterable)
        - Codebook   (column definitions and allowed values)
        - Summary    (counts by Reasoning, Category, Remedy and flags)

Run from the repository root:  python3 scripts/build_workbook.py
Requires: openpyxl
"""
import csv
from collections import Counter
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "statements_coded_v1.csv"
XLSX_OUT = ROOT / "data" / "statements_coded_v1.xlsx"

CODEBOOK = [
    ("Category", "Top-level group of the Reasoning value",
     "Acute event; Resource availability; Operational change; Other"),
    ("ID", "Row identifier: section letter and item number from docs/collection_v1.md, with a suffix when one statement gives several reasons",
     "Free text, e.g. A2-3"),
    ("Date", "Date as given in the source. Exact, approximate (approx), or unknown",
     "Free text"),
    ("Speaker", "Person or office making the statement",
     "Free text"),
    ("Primary_Secondary", "Whether the source is the speaker's own words or a report of them",
     "Primary, Secondary, Unverified (with the basis in brackets)"),
    ("Reasoning", "The cause the speaker cites, grouped to one word",
     "Staffing; Funding; Demand; Prioritization; Diversion; Tactics; Technology; Incident; Geography; Narrative"),
    ("Remedy_proposed", "The change the speaker proposes, or that follows from the cause they name",
     "None stated; Hire or fill staff; Divert call types; Change deployment or focus; Improve communication, data, or technology; Change dispatch or triage rules; Expand online reporting"),
    ("Remedy_basis", "How the remedy was identified",
     "Stated (the speaker names it); Implied (the coder infers it from the cause); None"),
    ("Predicted_effect", "Whether the speaker says the remedy or situation would change response times",
     "Improve; Not stated"),
    ("Effect_basis", "How the predicted effect was identified",
     "Stated; Implied; Claimed (unverified); None"),
    ("Link_type", "Whether the cause and an effect on response times are linked in the statement",
     "Explicit (linked in the statement); Implied (named together, no link); None"),
    ("Staff_shortage", "TRUE when the source cites too few officers or staff, or cuts that reduce them",
     "TRUE; FALSE"),
    ("Policy", "TRUE when the source cites a policy, directive, program or deployment change",
     "TRUE; FALSE"),
    ("Content", "Paraphrase of the statement. Quotations are short phrases only",
     "Free text"),
    ("Source_ref", "Section of docs/collection_v1.md where the source is listed with its URL",
     "Section reference, e.g. A1, F2"),
]


def build_statements(ws, rows, fields):
    ws.append(fields)
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="1F2937")
    for r in rows:
        ws.append([r[k] for k in fields])
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    for i, name in enumerate(fields, start=1):
        width = 60 if name == "Content" else 22
        ws.column_dimensions[get_column_letter(i)].width = width


def build_codebook(ws):
    ws.append(["Column", "Meaning", "Allowed values"])
    for c in ws[1]:
        c.font = Font(bold=True)
    for row in CODEBOOK:
        ws.append(list(row))
    for col, width in zip("ABC", (22, 80, 80)):
        ws.column_dimensions[col].width = width
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")


def build_summary(ws, rows):
    def block(title, counter):
        ws.append([title])
        ws.cell(row=ws.max_row, column=1).font = Font(bold=True)
        for key, n in counter.most_common():
            ws.append([key, n])
        ws.append([])

    ws.append(["Statement rows", len(rows)])
    ws.append([])
    block("Rows by Reasoning", Counter(r["Reasoning"] for r in rows))
    block("Rows by Category", Counter(r["Category"] for r in rows))
    block("Rows by Remedy_proposed", Counter(r["Remedy_proposed"] for r in rows))
    block("Rows by Remedy_basis", Counter(r["Remedy_basis"] for r in rows))
    block("Rows by Predicted_effect", Counter(r["Predicted_effect"] for r in rows))
    block("Rows by Link_type", Counter(r["Link_type"] for r in rows))
    block("Staff_shortage", Counter(r["Staff_shortage"] for r in rows))
    block("Policy", Counter(r["Policy"] for r in rows))
    ws.column_dimensions["A"].width = 36
    ws.column_dimensions["B"].width = 12


def main():
    with SRC.open(newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        rows = list(reader)

    wb = Workbook()
    build_statements(wb.active, rows, fields)
    wb.active.title = "Statements"
    build_codebook(wb.create_sheet("Codebook"))
    build_summary(wb.create_sheet("Summary"), rows)
    wb.save(XLSX_OUT)

    print(f"Wrote {XLSX_OUT.relative_to(ROOT)} ({len(rows)} rows)")
    print("Reasoning:", dict(Counter(r["Reasoning"] for r in rows)))
    print("Category:", dict(Counter(r["Category"] for r in rows)))
    print("Remedy:", dict(Counter(r["Remedy_proposed"] for r in rows)))


if __name__ == "__main__":
    main()
