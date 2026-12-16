---
name: slay-the-spire-ironclad-strength
title: "Ironclad Strength and HP spending"
description: "Measure Strength per hit and separate immediate HP costs from later recovery."
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Ironclad", "Strength", "Burning Blood", "Offering"]
sources:
  - {title: "Slay the Spire Wiki · Ironclad", url: "https://slay-the-spire.fandom.com/wiki/Ironclad"}
  - {title: "Slay the Spire Wiki · Heavy Blade", url: "https://slay-the-spire.fandom.com/wiki/Heavy_Blade"}
  - {title: "Slay the Spire Wiki · Offering", url: "https://slay-the-spire.fandom.com/wiki/Offering"}
  - {title: "Slay the Spire Wiki · Burning Blood", url: "https://slay-the-spire.fandom.com/wiki/Burning_Blood"}
  - {title: "Slay the Spire Wiki · Reaper", url: "https://slay-the-spire.fandom.com/wiki/Reaper"}
---

# Ironclad Strength and HP spending

Hover Strength below the HP bar and aim an Attack to check adjusted damage. Ordinary multi-hit attacks add Strength to every hit before Weak and Vulnerable.

- At 3 Strength a three-hit attack gains 9 total before multipliers. Heavy Blade uses **14 + 3 × Strength**, upgraded to **14 + 5 × Strength**.

- Limit Break doubles current Strength. Flex gives temporary Strength whose scheduled loss stays fixed, so doubling it can leave a positive balance after turn end.

![Strength +3 Extra attack damage · One normal hit +3 · Three normal hits +9 · Heavy Blade+ +15 · Burning Blood Heal 6 after combat](./assets/ironclad-strength.svg)

- **Offering** loses 6 HP, grants 2 Energy and draws three cards, five upgraded. Block cannot pay that cost. Check current HP before using it.

- **Burning Blood** heals 6 after combat if still equipped. It cannot rescue a lethal payment. Count any extra enemy hit caused by spending Energy on setup.

- Reaper heals from unblocked damage across targets. Strength and Vulnerable can increase the return. Enemy Block and Mark of the Bloom can reduce or erase it.
