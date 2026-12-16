---
name: balatro-hidden-cards
title: "Deducing face-down cards with Sort"
description: "Use visible neighbors and draw timing to narrow hidden ranks and suits."
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: en
os: [macos, windows, linux]
tags: ["The Fish", "The House", "The Mark", "The Wheel"]
sources:
  - title: "Balatro Wiki · The Fish"
    url: "https://balatrowiki.org/w/The_Fish"
  - title: "Balatro Wiki · The House"
    url: "https://balatrowiki.org/w/The_House"
  - title: "Balatro Wiki · The Mark"
    url: "https://balatrowiki.org/w/The_Mark"
---

# Deducing face-down cards with Sort

Click **Rank** below the hand. Cards sort from A down to 2 even when face down. A hidden card between two 9s must also be a 9 under ordinary rank sorting.

- Click **Suit** to group ♠ → ♥ → ♣ → ♦. A back between two visible hearts belongs to hearts under ordinary sorting. At group boundaries keep both possibilities open.

- Raise one hidden card to track it across sorts. A selection containing a hidden card may show **???**. Sorting yields constraints, never a guaranteed reveal of every card.

![One raised back • two constraints · 9♠ · ? Rank 9 · 9♣ · J♥ · ? Hearts · 6♥ · Rank 9 → Suit ♥ → 9♥](./assets/hidden-cards.svg)

- **The House** hides the opening deal. Discard a group to create visible reference points. **The Fish** hides replacements after playing but draws face up after discards.

- **The Mark** hides faces, normally J/Q/K. Look for the hidden band between A and 10. **The Wheel** rolls 1 in 7 per draw, so a back gives no rank clue.

- A face-down card still scores normally if eligible. After deducing it, restore any manual order for Glass or the first scoring face before playing.
