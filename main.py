import os

# v1 draft: hungry-printer gag, first person; simpler and less specific.
LINE = "I only jammed because I was hungry, and your report looked like the only snack in the office."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
