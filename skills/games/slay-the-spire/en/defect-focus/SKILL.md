---
name: slay-the-spire-defect-focus
title: "Defect passive values, Focus and burst output"
description: "Calculate Lightning, Frost, Dark and Plasma output at each trigger."
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Defect", "Focus", "Lightning", "Frost", "Dark", "Plasma"]
sources:
  - title: "Slay the Spire Wiki · Orbs"
    url: "https://slay-the-spire.fandom.com/wiki/Orbs"
  - title: "Slay the Spire Wiki · Focus"
    url: "https://slay-the-spire.fandom.com/wiki/Focus"
  - title: "Slay the Spire Wiki · Loop"
    url: "https://slay-the-spire.fandom.com/wiki/Loop"
---

# Defect passive values, Focus and burst output

Hover an orb above Defect to compare its passive and Evoke values. Read **Focus** under the health bar. Negative Focus can reduce standard output to zero.

- **Lightning** deals 3 damage to a random enemy at turn end or 8 when Evoked, adding Focus once to either. Electrodynamics makes Lightning hit all enemies.

- **Frost** grants 2 Block at turn end or 5 on Evoke, plus Focus. Two Frost at +2 Focus provide 8 passive Block. Dexterity and Frail do not change it.

![Orb · F means Focus Passive → Evoke · Lightning 3 + F → 8 + F · Frost 2 + F → 5 + F · Dark Grow 6 + F → stored · Plasma 1 Energy → 2 Energy](./assets/defect-focus.svg)

- **Dark** starts with 6 stored damage and grows by 6 plus Focus per passive. Evoke hits the enemy with the lowest current HP for the stored amount. Focus affects future growth.

- **Plasma** gives 1 Energy at turn start or 2 on Evoke. Focus does not affect it. Evoking it now trades future income for immediate plays.

- A rightmost Frost at +2 Focus gives 14 Block through Dualcast, then leaves the queue. Subtract its lost 4 passive Block when projecting end-turn defense.
