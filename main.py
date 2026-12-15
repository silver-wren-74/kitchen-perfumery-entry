import os

TEXT = """Sweet Iris No. 1 — 30 g, inspired by La Vie Est Belle's public notes
Top: blackcurrant oil 0.6 g, pear oil 0.8 g.
Heart: iris oil 0.7 g, jasmine oil 1.0 g, orange-blossom oil 0.7 g.
Base: praline accord 1.2 g, vanilla oil 0.8 g, patchouli oil 0.3 g, tonka-bean oil 0.4 g.
Carrier: perfumer's alcohol 23.5 g. (Fragrance oils total 6.5 g; batch totals 30.0 g.)
1. Tare a clean 50 ml glass bottle on a 0.1 g scale.
2. Weigh in base, then heart, then top oils, in that order.
3. Add alcohol, cap, roll gently 1 minute until clear.
4. Macerate 14 days in a dark cupboard; shake daily for 7 days, then leave still.
5. Filter through a coffee filter into a spray bottle; rest 24 hours.
Patch test first: dab one drop inside your elbow, wait 24 hours, and skip wearing it if redness or itching appears."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
