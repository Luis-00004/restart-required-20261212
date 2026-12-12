# The trivial update: one button moves two pixels.
UPDATE = "Restart in 10:00 to move one button two pixels"
# The timing: the worst possible moment, on purpose.
TIMING = "— mid-screen-share, naturally."
# The honesty: the snooze button was decorative, and the tabs pay for it.
HONESTY = "'Remind me later' was decorative; your 47 tabs are collateral."

LINE = " ".join([UPDATE, TIMING, HONESTY])

if not 1 <= len(LINE) <= 199:
    raise ValueError("popup line must be 1-199 characters")

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
