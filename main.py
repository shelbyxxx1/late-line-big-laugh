import os

LINE = "Sorry I'm late — my umbrella turned inside out, became a sail, and took me three streets in the wrong direction."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as output_file:
    output_file.write(LINE + "\n")
