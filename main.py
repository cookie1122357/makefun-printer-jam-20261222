import os

# v1 draft: hungry-printer gag, first person; funny but the stakes are vague.
LINE = "I ate your first three pages because nobody feeds me toner and then acts surprised when I improvise."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
