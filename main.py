"""Write the houseplant's one-line complaint to /output/entry.txt.

One text message from a thirsty houseplant to its owner after a week
without water. The gate requires 1-140 characters, at most 20 words,
a single line of UTF-8 text; the program checks that before writing.
"""

import os
import sys

LINE = "My soil's been dry all week. You put me on a coaster. Glad the table's protected."

# Gate self-check: 1-140 characters, at most 20 words, one line, no newline.
assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
assert len(LINE.split()) <= 20, "line must be at most 20 words"
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"

output_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
