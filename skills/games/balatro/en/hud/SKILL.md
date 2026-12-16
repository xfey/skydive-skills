---
name: balatro-hud
title: "Blind target and round score"
description: "Read the sidebar, distinguish the hand preview from banked points and calculate the gap."
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: en
os: [macos, windows, linux]
tags: ["HUD", "Round score", "Chips", "Mult"]
sources:
  - title: "Balatro Wiki · Gameplay loop"
    url: "https://balatrowiki.org/w/Run_Info"
  - title: "Balatro Wiki · Hands"
    url: "https://balatrowiki.org/w/Hands"
---

# Blind target and round score

Read **Score at least** in the upper-left Blind panel. Subtract **Round score** immediately below it to get the points still needed in this Blind.

- Click cards to raise them. The sidebar previews the hand name and level above **Chips × Mult** in blue and red. Card and Joker bonuses follow during play.

- Each completed hand adds its final product to Round score. Reaching the target ends play immediately, even with unused Hands.

![Sidebar • points still needed · Target 800 → Round score 530 → Gap 270 · Pair • level 1 · 10 Chips · × 2 Mult · Hands 2 · Discards 1 · $17 · Ante 2/8 · Round 4 · Average needed 135 per Hand](./assets/hud.svg)

- **Hands** counts plays left and **Discards** counts exchanges left. A normal start gives 4 and 3 respectively. The count under the cards measures hand size.

- The yellow dollar display is spendable cash. Below it, **Ante** tracks progress toward 8. **Round** increments on entering a Blind. Skips leave it unchanged.

- Missing the target with no plays or playable cards left ends the run. A new Blind resets the round score and refreshes the play and discard allowances.
