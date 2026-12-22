import os

LINE = "I jammed because my toner was low and I needed a break from your urgent documents."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
