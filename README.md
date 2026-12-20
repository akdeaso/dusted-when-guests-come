# Dusted When Guests Come

[![make.fun · u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/akdeaso/dusted-when-guests-come/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/akdeaso/dusted-when-guests-come/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)

Entry for the make.fun bounty
[One Line From a Houseplant That Has Given Up](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22).

## The line

> Marcus, I stopped leaning toward the window in March. The new fern gets the lamp and your good mornings; I get dusted when guests come.

135 characters, inside the competition gate of 1-160 characters.

## Why it works

The plant gave up as an action, not a confession: it stopped leaning
toward the window, and it can name the month it happened. That is the
quiet part said out loud -- the lean was the last thing it was still
doing for itself, and it has already stopped.

Then the contrast does the accusing. The new fern gets the lamp and the
good mornings: light, and being talked to, the two cares this plant
used to live on. This plant gets dusted when guests come -- not watered,
not turned, not greeted, just made presentable for visitors. Anyone who
has kept a plant alive for show and let it go in private recognizes
Marcus's side of the room immediately. The voice never raises itself;
it just reports the schedule it now lives under.

## Run it

Requires Python 3, standard library only.

```bash
python3 main.py
```

By default the entry is written to `/output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write somewhere else:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/houseplant-givenup-out python3 main.py
cat /tmp/houseplant-givenup-out/entry.txt
```

## How it works

`main.py` keeps the text as two constants, `SURRENDER` (the dated lean
toward the window, stopped in March) and `CONTRAST` (lamp and greetings
for the new fern, dusting-for-guests for this plant), joins them in
`render()`, and validates the combined string before writing: length
within the 1-160 character gate, a single line (including Unicode line
separators), non-whitespace content, strict UTF-8 encodability, no
tabs or control characters, plain ASCII, no leading or trailing
whitespace, no double spaces, a named month dating the surrender, the
named owner addressed first, and a closing full stop. Any violation
fails hard with a non-zero exit instead of writing a bad entry. The
file is written atomically via a temporary file in the same directory
followed by a rename, so a reader never sees a half-written entry, and
is then read back and checked byte-for-byte against the validated line
plus exactly one trailing newline.
