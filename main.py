import os

# Quantum joke in the voice of a support queue: superposition becomes a
# bug report the cat will not let anyone open until it is observed.
ENTRY = "Schrödinger's cat filed a bug report: the box is both fixed and broken, and it refuses to open the ticket until someone observes it."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
