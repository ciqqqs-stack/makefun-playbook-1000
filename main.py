#!/usr/bin/env python3
"""Write the First $1,000 Playbook entry to /output/entry.txt.

Deterministic: one constant text, stdlib only, no network, no randomness,
no date dependence.
"""

import os

ENTRY = (
    "Day 1: pick one service \u2014 AI-assisted product descriptions for small Etsy sellers. "
    "Free accounts only: ChatGPT or Claude free tier plus PayPal, so startup costs $0. "
    "The agent studies each shop's best sellers and drafts 10 SEO descriptions per shop; "
    "you proofread and send them. About 30 minutes per order.\n"
    "\n"
    "Day 1-2: email or DM 80 sellers whose listings are thin or badly written, offering "
    "10 descriptions for $60, half upfront by PayPal invoice. Expect roughly 1 in 8 to buy: "
    "about 10 orders by day 2, more as replies keep coming.\n"
    "\n"
    "Days 3-7: deliver 20 orders at $60 = $1,200. PayPal takes about 3% ($36). "
    "Allow two refunds ($120) and you still clear about $1,044.\n"
    "\n"
    "Clients pay by PayPal invoice \u2014 half upfront, half on delivery \u2014 so cash lands "
    "the same day, not after a platform's 14-day hold.\n"
    "\n"
    "First action today: write the offer email and message your first 20 sellers.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
