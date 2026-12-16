---
name: balatro-deck-preview
title: "Deck preview and remaining draws"
description: "Cross-check rank and suit counts against the full deck and estimate the chance of a hit."
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Deck", "Remaining cards", "Rank", "Suit"]
sources:
  - title: "Balatro Wiki · Playing cards"
    url: "https://balatrowiki.org/w/Playing_cards"
  - title: "Balatro Wiki · Hand size"
    url: "https://balatrowiki.org/w/Hand_size"
---

# Deck preview and remaining draws

Hover the **bottom-right deck pile** during play. Read the pile counter as cards left to draw over total deck size. The compact preview breaks the draw pile down by suit and rank.

- Trace a suit row across the rank columns. A count above one can come from copies. Sum a row for Flush outs or a column for matching ranks.

- Click the pile for the expanded deck view. Read deck effects and counts at left, inspect individual cards at right and hover for enhancements, editions and seals.

![Remaining cards • count K♥ once · Suit · K · Other ranks · Total · ♥ · 1 · 5 · 6 · ♠ ♣ ♦ · 2 · 12 · 14 · Total · 3 · 17 · 20 · 6 + 3 − 1 → 8 / 20 → 40%](./assets/deck-preview.svg)

- During a round compare **Remaining** with **Full Deck** at the top of the expanded view. Cards in hand and those already played or discarded still belong to the deck but normally cannot be drawn again this round.

- For overlapping outs, subtract the intersection once. With 6 hearts and 3 Kings including K♥, exactly 8 distinct cards satisfy either condition.

- With 8 hits among 20 unseen cards, one random draw hits 8/20. Two draws hit at least once with probability 1 − (12/20 × 11/19) ≈ 65%.
