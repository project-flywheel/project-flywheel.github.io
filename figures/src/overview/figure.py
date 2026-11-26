"""How Flywheel works: libraries feed a shared index, the tools act on it,
results go back to each library, and findings return to the index."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from web import *  # noqa: E402,F403

W, H = 1000, 430
TOP, SH = 30, 342   # stage top and height

# Libraries
stage(16, TOP, 180, SH, "Libraries", "in Lean")
for i, (cy, name) in enumerate(((112, "Library A"), (186, "Library B"), (260, "Library C"))):
    cylinder(58, cy, 40, 30)
    text(90, cy - 2, name, size=14, anchor="start")
    text(90, cy + 15, "own repository", size=12, font=SANSR, anchor="start", fill="#3A3A3A")
block_arrow(200, 284, 176)
text(242, 158, "declarations", size=12.5, font=SANSR)

# Flywheel: index, bus, tools, references
stage(290, TOP, 430, SH, "Flywheel", "shared tools")
text(338, 140, "shared index", size=12.5, font=SANSR)
database(338, 176)
path("M355,176 H380")
steps = ["1. Semantic search", "2. Deduplication", "3. Canonicalization",
         "4. Harmonization", "5. Theorem provers", "6. Refactoring",
         "7. Proof quality", "8. Miners", "9. Informalizers",
         "10. Faithfulness", "11. Orchestration"]
Y0, DY, SHT = 64, 27, 23
path(f"M380,{Y0 + SHT / 2} V{Y0 + (len(steps) - 1) * DY + SHT / 2}")
for i, t in enumerate(steps):
    y = Y0 + i * DY
    path(f"M380,{y + SHT / 2} H394")
    step(396, y, 200, SHT, t, "")
CANON_Y = Y0 + 2 * DY + SHT / 2      # row of canonicalization
HARM_Y = Y0 + 3 * DY + SHT / 2       # row of harmonization
stack(672, CANON_Y, ".lean", s=0.8)
text(672, CANON_Y - 45, "reference", size=12.5, font=SANSR)
text(672, CANON_Y - 31, "definitions", size=12.5, font=SANSR)
arrow(f"M650,{CANON_Y} H600")
gate(604, HARM_Y + 6, "checked in Lean")

# Results
block_arrow(724, 776, 176)
text(750, 158, "results", size=12.5, font=SANSR)
stage(780, TOP, 204, SH, "Results", "per library")
doc(816, 104, ".lean", s=1.0, medal=True)
text(844, 102, "Bridge lemma", size=14, anchor="start")
text(844, 118, "pull request", size=12, font=SANSR, anchor="start", fill="#3A3A3A")
badge(816, 190, ok=False, r=11)
text(844, 188, "Divergence", size=14, anchor="start")
text(844, 204, "report to maintainers", size=12, font=SANSR, anchor="start", fill="#3A3A3A")
badge(816, 262, ok=True, r=11)
text(844, 260, "No change", size=14, anchor="start")
text(844, 276, "already canonical", size=12, font=SANSR, anchor="start", fill="#3A3A3A")

# Feedback into the index
arrow(f"M882,{TOP + SH} V{TOP + SH + 30} H338 V196", dash="5 3.5")
note(610, TOP + SH + 34, "findings return to the index as training data")

write_svg("overview", W, H, "Libraries send declarations to a shared index. The Flywheel tools act on it: semantic search, deduplication, canonicalization against reference definitions, harmonization, theorem provers, refactoring, proof quality checkers, idea miners, informalizers, faithfulness checking, and orchestration, with results checked in Lean. Each library receives a bridge lemma as a pull request, a divergence report, or no change, and findings return to the index as training data.")
