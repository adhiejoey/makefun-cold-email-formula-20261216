#!/usr/bin/env python3
"""Reply 'send' — a cold-email formula any sales team can send.

The template is assembled line by line so each moving part is
easy to audit: four subject variants first, then an opener
anchored to a specific trigger, a measured-result proof line,
and a call to action that asks for one word — "send" — in
exchange for a three-line teardown instead of a deck. A day-3
follow-up and a day-10 breakup close the sequence, and the
postscript asks for the name of whoever actually owns the
pain. Placeholders stay in brackets so a sender fills them in
rather than shipping generic filler.

Executing this file prints the finished formula and stores it
as ``entry.txt``. Python standard library only.
"""

import os
from pathlib import Path

# One list item per line of the entry, in sending order.
# Joined with newlines below, this is 848 characters against
# a 1000-character cap. Edit the structure around these lines
# freely; the lines themselves are the submitted text.
# Order matters: subjects hook, trigger personalises, proof
# earns trust, and only then does the one-word CTA appear.
FORMULA_LINES = [
    "SUBJECTS: [First name], quick idea for [team] / [Trigger] at [Company]? / [Result] in [timeframe], no new hires / Worth a 12-minute look?",
    "Hi [First name] — saw [specific trigger: new hire, launch, post] at [Company]. Teams like yours usually lose [pain: hours/deals] to [problem]; [Product] fixes that by [one-line mechanism], and [similar customer] got [measured result] in [timeframe].",
    'Worth seeing? Reply "send" and I\'ll share a 3-line teardown for [Company] — no deck, no call unless you ask.',
    "— [Your name], [role]",
    "FOLLOW-UP (day 3): [First name], floating this up — want the teardown, or should I close the loop?",
    'BREAKUP (day 10): No reply usually means bad timing, not bad fit. I\'ll stop here; reply "later" and I\'ll check back next quarter.',
    "P.S. If [pain] is not yours to fix, who owns it at [Company]? A name is plenty — I will do the rest.",
]

ENTRY = "\n".join(FORMULA_LINES)


def destination_folder():
    """Decide where entry.txt should be written.

    Honours MAKEFUN_OUTPUT_DIR first, then the hosted
    runner's /output folder, then a local output/ folder.
    """
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    hosted = Path("/output")
    return hosted if hosted.is_dir() else Path("output")


def emit(entry_text):
    """Save *entry_text* to entry.txt and print it verbatim.

    A single trailing newline is added to the file only;
    the printed formula keeps its seven lines untouched.
    """
    folder = destination_folder()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(entry_text + "\n", encoding="utf-8")
    print(entry_text)


def main():
    # Deterministic by design: no clock, no randomness, no
    # input — two runs must agree byte for byte in rehearsal.
    emit(ENTRY)


if __name__ == "__main__":
    main()
