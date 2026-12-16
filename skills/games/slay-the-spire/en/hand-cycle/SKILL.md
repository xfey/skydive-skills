---
name: slay-the-spire-hand-cycle
title: "Hand limit and reshuffle timing"
description: "Predict the next draw, overflow and the cards eligible for a shuffle."
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Hand limit", "Shuffle", "Retain"]
sources:
  - title: "Slay the Spire Wiki · Draw Pile"
    url: "https://slay-the-spire.fandom.com/wiki/Draw_Pile"
  - title: "Slay the Spire Wiki · Discard Pile"
    url: "https://slay-the-spire.fandom.com/wiki/Discard_Pile"
  - title: "Slay the Spire Wiki · Retain"
    url: "https://slay-the-spire.fandom.com/wiki/Retain"
---

# Hand limit and reshuffle timing

Use the numbers on **Draw Pile** (`A`) and **Discard Pile** (`S`) beside the hand. Cards in hand, exhausted cards and active Powers are outside the next normal shuffle.

- Drawing the last card leaves the pile empty. A further draw request shuffles the discard pile into it. If both are empty the draw stops.

- With two left and room for five, draw two, shuffle, then draw three if available. A draw card still resolving is generally unavailable to that shuffle.

![Draw 5 2 left · Take 2 Pile empty · Shuffle Discard only · Take 3 Draw complete](./assets/hand-cycle.svg)

- The hand holds **10 cards**. Ordinary draws stop at ten and leave undrawn cards in the pile. Extra cards generated into a full hand normally fall into discard.

- Retaining seven cards leaves only three free slots for the normal five-card draw. Spend or discard surplus cards before a large draw effect.

- An effect that searches or inspects the current draw pile uses its own text. Scry stops at the bottom without pulling in the discard pile.
