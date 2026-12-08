import os

LINE = "Fry the seasoning powder in hot oil until it darkens and smells like a street stall, then pour in the water so the broth arrives already toasted and deep."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
