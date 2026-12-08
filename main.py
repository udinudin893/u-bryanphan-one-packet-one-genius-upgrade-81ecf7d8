import os

LINE = "Fry the noodle cake in smoking oil until its edges blister and crackle, then drown it in boiling broth so the crisp strands sigh and soften."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
