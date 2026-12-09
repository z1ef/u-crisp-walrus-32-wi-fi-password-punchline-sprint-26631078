"""Wi-Fi Password Punchline Sprint — one line of comedy about Wi-Fi passwords.

The joke: the guest network is the easiest door in the house — its password
is the first thing anyone tries — while the person who set it up can't get
his own laptop on it. Setup (a password so weak strangers guess it),
a specific number (47 strangers), then the snap: the owner is the one
locked out.
"""

import os

LINE = (
    "Our guest network password is 'guest123' — 47 strangers guessed it "
    "first try, and my own laptop has been locked out since Tuesday."
)

# The gate allows 1-140 characters; stay inside it.
if not 1 <= len(LINE) <= 140:
    raise SystemExit(f"Line is {len(LINE)} characters, outside the 1-140 gate.")
if LINE.strip() != LINE or "\n" in LINE:
    raise SystemExit("Line must be a single line with no surrounding whitespace.")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
# make.fun reads outputs as another user than the one the program runs as,
# so the file must be world-readable before the program exits.
os.chmod("/output/entry.txt", 0o644)

print(f"Wrote {len(LINE)} characters to /output/entry.txt")
