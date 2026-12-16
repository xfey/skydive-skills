---
name: balatro-sell-value
title: "Sell value, Swashbuckler and Temperance"
description: "Price a sale against lost Mult and calculate cash from Egg and Gift Card growth."
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Egg", "Gift Card", "Swashbuckler", "Temperance"]
sources:
  - title: "Balatro Wiki · The Shop"
    url: "https://balatrowiki.org/w/The_Shop"
  - title: "Balatro Wiki · Gift Card"
    url: "https://balatrowiki.org/w/Gift_Card"
  - title: "Balatro Wiki · Swashbuckler"
    url: "https://balatrowiki.org/w/Swashbuckler"
---

# Sell value, Swashbuckler and Temperance

Click an owned Joker or consumable to expose its **Sell** quote. Click away to keep it. Selling removes the card and pays the quoted amount.

- Normal sell value is half the current calculated cost rounded down, minimum $1, plus accumulated extra sell value. Discounts can lower the base.

- **Egg** adds $3 to its own sell value at each round end. **Gift Card** adds $1 to each owned Joker, itself included, and each stored consumable. These increases do not enter cash directly.

![Three Jokers • different totals · Egg $14 · Gift Card $6 · Swashbuckler $3 · Swashbuckler → 14 + 6 → +20 Mult · Temperance → 14 + 6 + 3 → $23](./assets/sell-value.svg)

- **Swashbuckler** adds Mult equal to the sell values of all other Jokers. An Egg worth $14 and Gift Card worth $6 give +20 Mult. Consumables contribute nothing.

- **Temperance** pays all Jokers’ combined sell value up to $50 without selling them. Include Swashbuckler itself. Even debuffed Jokers count.

- Use Temperance before selling a valuable Joker. Selling the $14 Egg later gains $14 once but also drops Swashbuckler by 14 Mult until replaced.
