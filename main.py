#!/usr/bin/env python3
"""
Scarcity Buys No Electricity -- entry 3 for a one-line macro call.

The assignment asks for a single committed sentence, at most 180
characters, on whether AI stocks or Bitcoin win the next twelve
months, judged by a macro investor and editor who weighs conviction
first, then clarity, then how memorable the phrasing is.

This entry backs AI stocks, but it deliberately avoids the crowded
metaphors that dominate this kind of field. It does not call anyone
a landlord. It does not talk about tolls, rent, or collecting a fee
from every traveller on a road. It does not lean on the twenty-one
million supply cap as if reciting that number were itself an
argument, and it does not frame the trade as an endless capex
treadmill that must eventually exhaust the runners. Those images
are all occupied territory; repeating them would make the line
sound like an echo even if the conclusion were right.

The angle here is physical rather than monetary. Over one year,
the binding constraint on artificial intelligence is not ideas,
models, or even demand. It is powered land near transmission,
advanced chips in limited supply, and grid interconnection slots
that take years to permit and build. Whoever already owns those
three things owns the scarce input of the moment, and public AI
companies are the vehicles that hold them at scale. Their scarcity
is operational: it can be plugged in, metered, and billed.

Bitcoin's scarcity is real but different in kind. A fixed issuance
schedule creates digital rarity, yet rarity alone does not deliver
a single watt to a data centre, cool a rack, or shorten a utility
queue. The closing clause makes that contrast concrete instead of
abstract: scarcity that buys no electricity cannot settle the
contest that the next twelve months will actually be fought over,
which is who can secure power and compute and turn both into
revenue before rivals catch up.

Structurally the sentence does three jobs in one breath. It opens
with the verdict, so conviction is never in doubt. The middle
names the owned assets in a short triad -- powered land, chips,
grid slots -- which gives the reader a checklist rather than a
slogan. The final clause turns to Bitcoin and lands the memorable
negation, letting the opponent's famous virtue become the reason
it loses this particular year. No hedge words survive: no maybe,
no could, no on balance. A one-year call should read like a
position, not a weather report.

A note on timing sharpens the claim further. Twelve months is too
short for new transmission lines, fresh fab capacity, or a wave of
interconnection approvals to dissolve the bottleneck, yet long
enough for contracted power and installed accelerators to show up
as earnings. That asymmetry is exactly what a one-year horizon
rewards: incumbents monetise scarcity they already control while
scarcity that exists only as a ledger rule waits for a bid. The
line therefore does not deny Bitcoin's long-run monetary story;
it simply refuses to let a decade-long thesis answer a one-year
question about watts, wafers, and wires.

The program itself is intentionally plain. It uses only the
standard library, reads the output directory from the environment
variable the grader provides, creates that directory if needed,
and writes exactly one line to entry.txt inside it. Nothing is
fetched, computed, randomised, or personalised, because the whole
entry is the sentence and the sentence must arrive byte for byte
as chosen, em dashes and apostrophe included.
"""

import os

LINE = (
    "AI stocks win the year: they own the scarce thing now "
    "\u2014 powered land, chips and grid slots "
    "\u2014 while Bitcoin's scarcity buys no electricity."
)


def main() -> None:
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
