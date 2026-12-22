import os

# v2 final: concrete page number + 5 p.m. deadline raise the stakes over v1;
# punchline (paperweight) sits in the back half, first person throughout.
LINE = "I jammed on page 47 because my toner was low and your 5 p.m. 'urgent' deadline needed a paperweight."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
