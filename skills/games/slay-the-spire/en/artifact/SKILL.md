---
name: slay-the-spire-artifact
title: "Debuff stacks and Artifact timing"
description: "Separate stat changes, turn counters and delayed losses when protecting a temporary buff."
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Artifact", "Flex Potion", "Speed Potion"]
sources:
  - title: "Slay the Spire Wiki · Artifact"
    url: "https://slay-the-spire.fandom.com/wiki/Artifact"
  - title: "Slay the Spire Wiki · Strength"
    url: "https://slay-the-spire.fandom.com/wiki/Strength"
  - title: "Slay the Spire Wiki · Dexterity"
    url: "https://slay-the-spire.fandom.com/wiki/Dexterity"
---

# Debuff stacks and Artifact timing

Hover icons under the HP bar. Strength adds damage per normal attack hit. Dexterity adds Block to ordinary card grants. Both can go negative.

- Weak, Vulnerable and Frail numbers show turns remaining. Applying two more Weak to one remaining gives three turns at the same reduction.

- Each **Artifact** charge cancels one debuff application, even several stacks applied at once. A move inflicting three different debuffs can consume three charges.

![Artifact 1 Blocks one application · Flex Potion +5 Strength · Loss blocked Keep +5 · Speed Potion +5 Dexterity · Loss blocked Keep +5 instead](./assets/artifact.svg)

- Against Artifact, apply a less important debuff first. Check that the shield icon count drops before committing Poison, Weak or a large Strength reduction.

- With Artifact ready, Flex Potion grants 5 Strength and the charge blocks the scheduled loss. Speed Potion works the same way for 5 Dexterity. The gain lasts this combat.

- Gaining Artifact after the potion can also intercept the actual end-turn loss if the charge survives. Removing the pending loss with Orange Pellets also keeps the gain.
