"""One-cell ledger: the entry text for the make.fun spreadsheet bounty.

The formula inside ENTRY turns a messy two-column sales dump (customer in
column A, amount in column B) into sorted per-customer totals with a single
spilling formula, instead of one hand-built filter or pivot per customer.
It runs unchanged in Google Sheets and Excel 365: LET names the sorted
unique customer list once, MAP walks that list, and SUMIFS totals each
customer's amounts, so blanks vanish and text amounts never inflate a sum.
"""

import os

ENTRY = """THE ONE-CELL LEDGER — per-customer totals, no pivot table.

Paste in D2 (names A2:A5001, amounts B2:B5001; Sheets & Excel 365):
=LET(u,SORT(UNIQUE(FILTER(A2:A5001,A2:A5001<>""))),HSTACK(u,MAP(u,LAMBDA(c,SUMIFS(B2:B5001,A2:A5001,c)))))

In -> spilled result:
Ana 120 | Ana 150
Budi 75 | Budi 75
Ana 30  | Citra 200
(blank) 999
Citra 200
Budi "50" (text)

When: month-end, when 5,000 pasted order rows must become one sorted total
per customer. Hand-filtering 40 customers at ~90s each is ~60 minutes;
this spills the same ledger in one paste.

Error checklist:
- #SPILL!/#REF!: clear cells below/right of D2; the spill needs room.
- Total looks low: text amounts (Budi's "50") are skipped silently —
  reformat B as numbers; test with =ISNUMBER(B2).
- One customer, two rows: "Ana" vs "Ana " (trailing space) split; clean
  column A first. Blank-name rows drop on purpose.
- Missing rows: both ranges must span the same rows — widen both past
  5001 together, never just one."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
