"""First draft: generic printer excuse (to be revised)."""
import os

LINE = "I jammed because I am tired and the paper was crooked."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
