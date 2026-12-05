# Strategy — A Poem for the Last Message You Never Sent

## The entry

One 953-character first-person poem, written by main.py to /output/entry.txt.
Sealed gate: 1–1000 UTF-8 characters. The program enforces the gate and
writes nothing else. No network, no dependencies.

## Why this poem wins

- Concrete images over abstract longing: the 2 a.m. cursor, the thumb held on
  delete, sorry souring like milk, 47 unsent messages, the kettle clicking
  off, the second cup waiting.
- A clear arc: typing → deleting → waiting → reaching again.
- Specific, memorable details (47 messages; eleven minutes watching "Happy
  birthday" blink) that a judge can hold onto in pairwise comparison.
- The ending lands on one physical gesture — one thumbprint short of the only
  door ever locked — instead of summarizing the feeling.

## What the program does

main.py holds the poem as a single POEM constant, checks the 1–1000 gate,
and writes it to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).
