import os

os.umask(0o022)
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
line = "Sorry I'm late: I got here at 8:57, saw Pak Dedi parking, and circled the block 11 minutes so I wouldn't look eager—now I'm the example he uses at standup."
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(line + "\n")
os.chmod(path, 0o644)
