#!/usr/bin/env python3
"""Missing pages patch for gen_fit_part2.py: configurator, checklist, sweep, estimator, plans."""
import os
P = os.path.expanduser("~/deploylocal-muse-worktree/tools/gen_fit_part2.py")
s = open(P).read()
anchor = "# ---------- SCHEDULE ----------"
assert s.count(anchor) == 1
block = open(os.path.expanduser("~/deploylocal-muse-worktree/tools/missing_pages.txt")).read()
s = s.replace(anchor, block + "\n" + anchor)
open(P, "w").write(s)
print("inserted", len(block), "chars")
