# The trivial update: one button moves two pixels left, nothing else changes — that is the joke.
UPDATE = "Restart in 10:00 to move one button two pixels left."
# The collateral: things that cannot be restored from a tab.
TIMING = "I will also lose your audiobook place,"
# The honesty: the restart takes the draft and the take with it.
HONESTY = "your half-typed apology, and the take you finally nailed."

LINE = " ".join([UPDATE, TIMING, HONESTY])

if not 1 <= len(LINE) <= 199:
    raise ValueError("popup line must be 1-199 characters")

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
