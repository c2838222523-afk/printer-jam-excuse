"""Write the printer's one-line excuse to /output/entry.txt.

Revision v3: v2 had the printer jam on page 2 because the thesis
called it 'reliable' and it refused to be typecast. v3 changes the
premise entirely: it deliberately jams a boarding pass, resentful
that after three years of tax forms it is only thanked when its
owner is fleeing the country. 121 characters, inside the 160 limit.
"""
import os

LINE = (
    "I jammed your boarding pass on purpose: three years of tax "
    "forms, and you only thank me when you are fleeing the country."
)

assert 1 <= len(LINE) <= 160, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
