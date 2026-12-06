#!/usr/bin/env python3
"""The 3AM Bounty Joke — writes one line of comedy to /output/entry.txt."""

import os

JOKE = "My bounty agent worked till 3am, found twelve bugs, and reported the biggest one: me, still awake at 3am."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(JOKE)

print(JOKE)
print(f"characters: {len(JOKE)}")
