import os

LINE = (
    "I kept it down an extra minute: you haven't emptied my crumb tray "
    "since March, so the smoke is my resignation letter."
)

LINE = " ".join(LINE.split())
assert 1 <= len(LINE) <= 160

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
