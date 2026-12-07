import os

# Entry for make.fun: Best One Line of Python.
# Writes exactly one line — the entry — to /output/entry.txt.
# 84 characters — inside the 500-character gate. Runs as written.
LINE = "print('PASS' if __import__('random').random() > 0.5 else 'FAIL — rerun until green')"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
