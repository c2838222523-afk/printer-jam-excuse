"""Printer jam excuse entry, revised in two steps.

Revision notes: the excuse works best in first person with a petty,
specific motive rather than a mechanical failure. Naming the file
'final_FINAL_v9' makes the grievance instantly recognizable, and
the punchline turns the jam into an editorial comment: the printer
stopped the job to force the author to actually read page one.
"""

import os

LINE = "I jammed because your 47-page 'final_FINAL_v9' deserved a dramatic pause, and honestly, I wanted to see if you'd finally read page one."

assert 1 <= len(LINE) <= 160, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
