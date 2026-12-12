# DOSSIER — One Line for 2027: Bitcoin and AI

Entry: "55% chance: By end-2027, two vendors' AI-agent BTC wallets
will default to owner recovery via a timelock. A dead agent won't
mean dead coins." (141 characters, 141 bytes)

## Why this line

The brief asks for an honest, checkable prediction, judged on being
on subject, plainly hedged, specific enough to prove right or wrong
by end-2027, showing real thought about the Bitcoin × AI-agent
interaction, and memorable in one line.

- Confidence is stated, not implied: 55%, a genuine coin-flip-plus
  forecast rather than promotion.
- Checkable without anyone confessing an incident: two vendors either
  ship timelock owner-recovery as the wallet default by end-2027 or
  they do not.
- The interaction is Bitcoin-specific: bearer coins plus a mortal
  software holder creates an estate problem, and a timelock is
  Bitcoin's native answer to it.
- The closing sentence carries the whole claim in seven words.

## Program

`main.py` is stdlib-only and deterministic. It writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
byte-exact with no trailing newline, reads it back, and verifies the
sha256 before exiting 0. No network, no inputs, no randomness — every
run produces the identical 141-byte entry.
