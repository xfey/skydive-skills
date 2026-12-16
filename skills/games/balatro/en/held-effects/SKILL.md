---
name: balatro-held-effects
title: "Held Queens, Kings and Steel"
description: "Arrange unplayed cards for Shoot the Moon, Baron, Mime and round-end payouts."
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Steel", "Baron", "Mime", "Shoot the Moon"]
sources:
  - title: "Balatro Wiki · Activation sequence"
    url: "https://balatrowiki.org/w/Scoring"
  - title: "Balatro Wiki · Mime"
    url: "https://balatrowiki.org/w/Mime"
---

# Held Queens, Kings and Steel

Leave the desired cards lowered in the bottom fan. After played cards finish scoring, the game checks cards still in hand **left to right**, before drawing replacements.

- **Shoot the Moon** adds 13 Mult for each held Queen. **Baron** gives ×1.5 per held King. Drag Queens left of Kings to multiply the additions.

- Steel gives ×1.5 before that card’s held Joker effects. A Steel King with Baron gives ×2.25. Playing that King removes both held bonuses for this hand.

![Held order • start at 3 Mult · Q♥ +13 → Steel K♣ ×1.5 → Baron ×1.5 → Mult 36 · Steel K♣ ×1.5 → Baron ×1.5 → Q♥ +13 → Mult 19.75](./assets/held-effects.svg)

- **Mime** repeats each held ability once. A Red Seal adds another repetition. That Steel King with both now gives (1.5 × 1.5)³ ≈ ×11.39.

- A held card’s Foil, Holographic or Polychrome does not score from simply staying in hand. Debuffed cards also lose their held abilities.

- At round end, Gold pays $3 and Blue Seal creates the winning hand’s Planet if space remains. Mime repeats those checks separately from hand scoring.
