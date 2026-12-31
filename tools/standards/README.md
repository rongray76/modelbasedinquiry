# Standards on the Example units page

The cards on `content/units-phenomena/example-units.html` carry `data-pe` (NGSS), `data-az` (Arizona 2018) and `data-teks` (Texas TEKS),
plus one `.uc-pe` code line per set (`data-set="ngss|az|teks"`). The page script's `SETS` object holds each set's code statements.

- NGSS codes come from each unit's Unit at a Glance and Stage 1 Part A Step 4. Statements are official NGSS wording.
- Arizona and TEKS matches were drafted by Claude from unit content and approved by Ron (Dec 17, 2026): content standards only,
  within the unit's grade band; Arizona high school includes HS+B and HS+C "Plus" standards.
- `arizona-2018.json`: statements pulled from ADE's Word files (K-2, 3-5, 6-8, HS; updated 12/22/21 and 3/29/22).
- `texas-teks.json`: student expectations from 19 TAC Chapter 112 (ch112a/b/c PDFs from TEA, Aug 2024 update). Codes: grade.strand+letter
  (7.8A); B = Biology, C = Chemistry, P = Physics, IPC, ENV = Environmental Systems, ESS = Earth Systems Science.
- `apply_ngss.py` and `apply_states.py` were one-time scripts that wrote the markup; they record the mappings but won't rerun on the
  current page. To add a unit, copy an existing card's attributes and code lines, and add any new codes to `SETS`.

- Dec 31, 2026: codes for Little Boy (HS+C.P1U1.1, HS+C.P1U3.8; C.14A, C.14B) and the added 5.13A for Emperor penguins were drafted by Claude; Ron to review.
