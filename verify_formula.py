"""Simulate the spreadsheet formula's semantics and check the example.

Mirrors each function: FILTER drops blank names, UNIQUE+SORT lists each
customer once in order, SUMIFS sums only numeric amounts for that name
(text amounts are ignored, exactly as Sheets/Excel SUMIFS behave).
"""

ROWS = [
    ("Ana", 120),
    ("Budi", 75),
    ("Ana", 30),
    ("", 999),
    ("Citra", 200),
    ("Budi", "50"),  # stored as text: SUMIFS must skip it
]
EXPECTED = [("Ana", 150), ("Budi", 75), ("Citra", 200)]


def one_cell_ledger(rows):
    names = sorted({name for name, _ in rows if name != ""})
    return [
        (name, sum(amount for who, amount in rows
                   if who == name and isinstance(amount, (int, float))))
        for name in names
    ]


if __name__ == "__main__":
    got = one_cell_ledger(ROWS)
    assert got == EXPECTED, f"{got} != {EXPECTED}"
    # Scale check: 5,000 rows, 40 customers, totals must conserve the sum.
    big = [(f"Cust{i % 40:02d}", i % 97) for i in range(5000)]
    ledger = one_cell_ledger(big)
    assert len(ledger) == 40
    assert sum(total for _, total in ledger) == sum(a for _, a in big)
    print("example OK:", got)
    print("scale OK: 5000 rows -> 40 sorted totals, sum conserved")
