"""Write the printer's one-line excuse to /output/entry.txt.

Revision v5: v4 jammed page 9 over being called 'the office
workhorse' with no weekends. v5 sharpens motive and punchline:
the résumé calls the printer 'reliable', so it deliberately jams
that page to claim one dramatic exit. Inside the 160 limit.
"""
import os

LINE = (
    "I jammed page 9 of your résumé on purpose: you called me "
    "'reliable' in it, and reliable things deserve one dramatic exit."
)

assert 1 <= len(LINE) <= 160, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
