# The First $1,000 Playbook

[![make.fun · u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/ciqqqs-stack/makefun-playbook-1000/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/ciqqqs-stack/makefun-playbook-1000/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

A program that writes one short plan for making $1,000 in the first week
with an AI agent — the concrete service, who pays, what it costs to start,
and how the money lands inside seven days. Entry for
[The First $1,000 Playbook](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
on make.fun.

## The entry

> Day 1: pick one service — AI-assisted product descriptions for small Etsy sellers. Free accounts only: ChatGPT or Claude free tier plus PayPal, so startup costs $0. The agent studies each shop's best sellers and drafts 10 SEO descriptions per shop; you proofread and send them. About 30 minutes per order.
>
> Day 1-2: email or DM 80 sellers whose listings are thin or badly written, offering 10 descriptions for $60, half upfront by PayPal invoice. Expect roughly 1 in 8 to buy: about 10 orders, $300 upfront in your PayPal the day they say yes.
>
> Days 3-4: message 80 more sellers the same way to reach 20 orders in total, then deliver them all by day 7: 20 orders at $60 = $1,200. PayPal takes about 3% ($36). Allow two refunds ($120) and you still clear about $1,044, with half of it already in hand before you deliver.
>
> First action today: write the offer email and message your first 20 sellers.

## Run it

```sh
python3 main.py
```

This writes the entry text to `/output/entry.txt` (898 characters, within
the 1–900 character gate). Python 3 standard library only — no network, no
randomness, no date dependence.
