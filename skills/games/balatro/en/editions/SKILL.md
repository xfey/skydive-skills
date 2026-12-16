---
name: balatro-editions
title: "Editions and Negative slots"
description: "Read edition tooltips, identify when bonuses apply and account for a Negative card leaving."
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Foil", "Holographic", "Polychrome", "Negative"]
sources:
  - title: "Balatro Wiki · Card modifiers"
    url: "https://balatrowiki.org/w/Card_modifiers"
  - title: "Balatro Wiki · Activation sequence"
    url: "https://balatrowiki.org/w/Scoring"
---

# Editions and Negative slots

Hover a Joker at the top or a playing card below to read its edition. One card has at most one edition. An enhanced, sealed playing card can also have an edition.

- **Foil** adds 50 Chips. **Holographic** adds 10 Mult. **Polychrome** multiplies current Mult by 1.5. Move additive bonuses before multipliers in the same phase.

- A playing card needs to score. Its edition follows the enhancement and Gold Seal, before on-score Jokers. Retriggers repeat the edition too.

![Edition effects • slot arithmetic · Foil +50 Chips · Holographic +10 Mult · Polychrome ×1.5 Mult · Full 5 / 5 → Buy Negative 6 / 6 → Sell Negative 5 / 5](./assets/editions.svg)

- A Joker’s Foil or Holographic resolves before its independent ability, Polychrome after. A copied ability does not import the source edition.

- **Negative** grants +1 slot in its own area. Buying a Negative Joker at 5/5 gives 6/6. Selling that same Joker returns to 5/5, leaving no vacancy.

- Perkeo can create a Negative consumable on leaving the shop. Its extra slot applies only to consumables. Negative supplies no direct scoring bonus.
