---
name: balatro-hand-rules
title: "Hand recognition with rule Jokers"
description: "Separate Splash scoring from Four Fingers, Shortcut and Smeared Joker hand checks."
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Four Fingers", "Shortcut", "Splash", "Smeared Joker"]
sources:
  - title: "Balatro Wiki · Four Fingers"
    url: "https://balatrowiki.org/w/Four_Fingers"
  - title: "Balatro Wiki · Shortcut"
    url: "https://balatrowiki.org/w/Shortcut"
  - title: "Balatro Wiki · Poker hands"
    url: "https://balatrowiki.org/w/Poker_hands"
---

# Hand recognition with rule Jokers

Select cards and read the hand name above the blue and red values. Hand recognition chooses the base. Only cards that score can activate on-score abilities.

- **Splash** lets all played cards score. A Pair with three extras keeps its Pair base but the extras now contribute Chips and scoring effects.

- **Four Fingers** allows a four-card Straight or Flush. In five cards, the four forming the sequence and the four matching suit can differ and still yield Straight Flush.

![Four Fingers • one Straight Flush · Cards · 2♠ · 3♠ · 4♦ · 5♠ · 10♠ · Straight · 2 · 3 · 4 · 5 · — · Flush · ♠ · ♠ · — · ♠ · ♠](./assets/hand-rules.svg)

- **Shortcut** allows steps of one or two ranks, even several gaps, as in 2–4–5–7–9. It keeps the card count requirement and cannot wrap past A.

- **Smeared Joker** treats hearts and diamonds alike and clubs and spades alike. High Contrast colors leave these pairs unchanged. Wild cards can satisfy any suit.

- Debuffed ordinary cards still complete patterns but add zero Chips and trigger no scoring effects. A debuffed Wild reverts to its printed suit.
