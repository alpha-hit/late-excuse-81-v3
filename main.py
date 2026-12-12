#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late -- FINAL polish (round 3).

Round 1 ranked 2869 of 2894 with a smoking-train line. Round 2
ranked 4233 of 4245 with a lift playing hold music. Both angles
are burned, along with snooze/alarm, traffic and the cat. The
final polish moves the humiliation indoors, to the office door:
the badge itself decides who belongs.

WIN METHOD -- three ORIGINAL candidates drafted in-session:

  A (CHOSEN -- the badge verdict): "I'm late because my office
  badge let Priya in, rejected me 14 times, then beeped green
  for the delivery man carrying a single printer toner." Most
  specific (a named colleague, an exact rejection count, one
  single toner), freshest angle (access control as workplace
  status), escalating absurdity (colleague in, me out fourteen
  times, stranger in), punchline last (the toner), 25 words.

  B (rejected -- the self-moving meeting): "I'm late because my
  9:00 meeting moved itself to 8:30, invited my manager, and
  marked me 'declined' before I'd even opened my laptop." Good
  workplace stakes and exact times, but calendar-automation
  jokes are a crowded field and the laptop ending is softer.

  C (rejected -- the nested dentist): "I'm late because my 8:40
  dentist found a second appointment inside the first, and by
  9:15 I was numb to argue with the payment plan." The payment
  plan is a strong punchline, but there are no workplace stakes
  and 'numb to argue' reads slightly forced.

Deterministic, stdlib-only. Verifies the line (one line, pinned
counts, all beats, no banned burned angles), prints it, writes
entry.txt to $MAKEFUN_OUTPUT_DIR (or beside this file when the
variable is unset), and reads it back byte-exact.
"""

import os
import sys

COLLEAGUE = "Priya"
REJECTIONS = 14

BADGE_LOG = (
    ("admitted", "let %s in" % COLLEAGUE),
    ("rejected", "rejected me %d times" % REJECTIONS),
    ("admitted", "beeped green for the delivery man"),
)

ENTRY = (
    "I'm late because my office badge %s, %s, then %s "
    "carrying a single printer toner."
    % (BADGE_LOG[0][1], BADGE_LOG[1][1], BADGE_LOG[2][1])
)

EXPECTED_WORDS = 25  # pinned from the first run: 25 words, 140 chars
EXPECTED_CHARS = 140

BANNED = (
    "train", "smoke", "platform",        # round-1 angle, burned
    "lift", "elevator", "hold music",    # round-2 angle, burned
    "snooze", "alarm", "traffic", "cat",  # prompt-banned angles
    "gps", "goose", "geese",             # twin entry's angle
)

BEATS = (
    "my office badge",       # setup: the gatekeeper
    "let Priya in",          # first verdict: colleague admitted
    "rejected me 14 times",  # escalation: exact humiliation count
    "beeped green",          # turn: the stranger is waved through
    "single printer toner",  # payoff: the mundane prize
)


def check(entry):
    failures = []
    if "\n" in entry:
        failures.append("not exactly one line")
    if EXPECTED_WORDS and len(entry.split()) != EXPECTED_WORDS:
        failures.append("words %d != %d" % (len(entry.split()), EXPECTED_WORDS))
    if EXPECTED_CHARS and len(entry) != EXPECTED_CHARS:
        failures.append("chars %d != %d" % (len(entry), EXPECTED_CHARS))
    for beat in BEATS:
        if beat not in entry:
            failures.append("beat missing: %r" % beat)
    for word in BANNED:
        if word in entry.lower():
            failures.append("banned/burned word present: %r" % word)
    if not 15 <= len(entry.split()) <= 25:
        failures.append("outside the 15-25 word one-liner window")
    if "  " in entry:
        failures.append("double space")
    # Revision: the escalation only works in order -- colleague in,
    # me rejected, stranger in -- and the toner must land last.
    positions = [entry.find(beat) for beat in BEATS]
    if positions != sorted(positions):
        failures.append("beats out of escalation order")
    if [verdict for verdict, _ in BADGE_LOG] != [
            "admitted", "rejected", "admitted"]:
        failures.append("badge verdict sequence drifted")
    if REJECTIONS != 14 or entry.count("14 times") != 1:
        failures.append("rejection count drifted from the pinned 14")
    if not entry.endswith("a single printer toner."):
        failures.append("does not end on the punchline")
    return failures


def main():
    failures = check(ENTRY)
    if failures:
        for failure in failures:
            print("GATE FAIL: %s" % failure, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__))
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as handle:
        handle.write((ENTRY + "\n").encode("utf-8"))
    os.chmod(out_path, 0o644)
    with open(out_path, "rb") as handle:
        on_disk = handle.read()
    if on_disk != (ENTRY + "\n").encode("utf-8"):
        print("GATE FAIL: read-back mismatch", file=sys.stderr)
        return 1
    print(ENTRY)
    print("words: %d  chars: %d  lines: 1  beats: %d/%d"
          % (len(ENTRY.split()), len(ENTRY), len(BEATS), len(BEATS)))
    print("wrote %s" % out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
