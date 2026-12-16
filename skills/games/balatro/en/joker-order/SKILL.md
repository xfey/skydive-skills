---
name: balatro-joker-order
title: "Joker order and compounding Mult"
description: "Drag additive effects ahead of multipliers within the same scoring phase."
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Jokers", "+Mult", "×Mult", "Polychrome"]
sources:
  - title: "Balatro Wiki · Activation sequence"
    url: "https://balatrowiki.org/w/Scoring"
  - title: "Balatro Wiki · Card modifiers"
    url: "https://balatrowiki.org/w/Card_modifiers"
---

# Joker order and compounding Mult

Hold a Joker in the top row, drag it across neighboring cards and release in its new slot before **Play Hand**. Hover to distinguish **+Mult** from **X Mult**.

- For independent scoring effects place +Mult on the left and ×Mult on the right. Starting at 4 Mult, +10 then ×3 yields 42. Reversing them yields 22.

- Each later ×2 doubles every earlier addition. With n doublers, an early +10 contributes 10 × 2ⁿ Mult. A last-slot +10 still contributes only 10.

![100 Chips • starting Mult 4 · +10 14 → ×3 42 → Score 4,200 · ×3 12 → +10 22 → Score 2,200](./assets/joker-order.svg)

- Flat Chips can sit on either side of a pure Mult effect. Preserve any adjacency needed by Blueprint, which copies the Joker immediately to its right.

- Check timing first. Photograph doubles during face-card scoring, ahead of an independent +Mult Joker anywhere in the row. Move other on-score additions ahead of Photograph.

- On a single Joker, Foil or Holographic applies before its independent ability and Polychrome after it. An edition can change the best position of a card with no scoring ability.
