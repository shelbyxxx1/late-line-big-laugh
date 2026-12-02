"""Write the selected late-to-work one-liner to the make.fun output file."""

import os

LINE = "Sorry I'm late — my umbrella turned inside out, became a sail, and took me three streets in the wrong direction."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "entry.txt")
with open(output_path, "w", encoding="utf-8", newline="\n") as output_file:
    output_file.write(LINE + "\n")

with open(output_path, "r", encoding="utf-8", newline="") as output_file:
    written_text = output_file.read()
assert written_text == LINE + "\n" and 1 <= len(written_text[:-1]) <= 140
