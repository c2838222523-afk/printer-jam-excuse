"""Write the printer's one-line excuse to /output/entry.txt.

Revision: v1 was generic tiredness. v2 gives this printer a specific
grudge with a motive: the thesis thanked it as 'reliable', it jammed
on page 2 in protest, and the punchline is its refusal to be
typecast. First-person printer voice, 113 characters, inside 160.
"""
import os

LINE = (
    "I jammed on page 2 because your thesis called me 'reliable' "
    "in the acknowledgements, and I refuse to be typecast."
)

assert 1 <= len(LINE) <= 160, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
