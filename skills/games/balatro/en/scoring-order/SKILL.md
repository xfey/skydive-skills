---
name: balatro-scoring-order
title: "From hand base to final score"
description: "Trace each scoring phase and identify which bonuses a retrigger repeats."
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Chips", "Mult", "Scoring", "Activation"]
sources:
  - title: "Balatro Wiki · Activation sequence"
    url: "https://balatrowiki.org/w/Scoring"
  - title: "Balatro Wiki · Activation Type"
    url: "https://balatrowiki.org/w/Activation_Type"
---

# From hand base to final score

Watch the blue **Chips** and red **Mult** in the left sidebar after **Play Hand**. Start from the recognized hand’s current level. Boss rules and on-play effects can intervene before cards score.

- **Played cards** score left to right. For each scoring card count rank Chips (2–10 at face value, J/Q/K 10, A 11), enhancement, Gold Seal, edition, then on-score Jokers in row order.

- Resolve that card’s retriggers before moving on. Then scan cards **held in hand** left to right, applying Steel before effects such as Baron on each card.

![Level 1 Pair • two 8s · Base 10 × 2 → Played +16 26 × 2 → Steel ×1.5 26 × 3 · Joker +4 26 × 7 → Final 182](./assets/scoring-order.svg)

- **Joker area** resolves independent abilities and editions from left to right. A Joker already used for an on-score effect only contributes its applicable effects here.

- Observatory applies matching held Planets after Jokers. Plasma Deck then balances Chips and Mult. Multiply final Chips by final Mult and round the product down once.

- With two plain 8s, one held Steel card and a +4 Mult Joker, a level 1 Pair scores (10 + 16) × (2 × 1.5 + 4) = **182**.
