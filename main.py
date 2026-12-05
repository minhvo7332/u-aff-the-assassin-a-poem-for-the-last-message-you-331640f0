#!/usr/bin/env python3
"""A Poem for the Last Message You Never Sent.

make.fun competition u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0.

The entry is one poem in English. The program writes exactly that poem to
/output/entry.txt (MAKEFUN_OUTPUT_DIR when set) and nothing else. The sealed
gate requires UTF-8 text of 1-1000 characters, not only whitespace; the
judge then compares poems two at a time. The poem below is 953 characters,
inside that gate. No network, no extra files.
"""

import os

POEM = """The cursor blinked at 2 a.m. and I typed it all —
I'm sorry. I miss you. Come home. — then held my thumb
on delete until the words went out one by one,
like lights going off in a house I no longer live in.

I told myself the morning would make it smaller,
that sorry keeps, like bread, like milk, in the cold.
It doesn't. Sorry sours. By noon the sentence
had grown a skin I couldn't lift, and the phone
went quiet in my hand, and I put it down.

Three winters now, and your number still sits
in my phone under the name I gave you when we
were still a we. 47 messages, unsent,
every one beginning the same way: I meant to say —

Your birthday came in April. I typed Happy birthday
and watched it blink for eleven minutes, then deleted that too.

The kettle still clicks off at the same second.
The second cup still waits on the counter, untouched.
And I still reach for the phone at 2 a.m., and stop,
one thumbprint short of the only door I ever locked."""

# Fail loudly rather than write an entry the gate would refuse: the sealed
# scorer requires UTF-8 text of 1-1000 characters, not only whitespace.
if not 1 <= len(POEM) <= 1000 or not POEM.strip():
    raise SystemExit(
        f"poem is {len(POEM)} characters, outside the 1-1000 gate"
    )

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(POEM + "\n")
