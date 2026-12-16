---
name: civ6-combat-strength
title: "Combat preview and exponential damage"
description: "Calculate damage from effective strength and locate terrain, flanking and support modifiers."
app: civilization-6
app_name: "Civilization VI"
app_version: "Gathering Storm"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Combat Strength", "Flanking", "Support", "Damage"]
sources:
  - title: "Civilopedia · Unit Combat Statistics"
    url: "https://www.civilopedia.net/en-US/gathering-storm/concepts/combat_5/"
  - title: "Civilopedia · Combat Bonuses"
    url: "https://www.civilopedia.net/en-US/gathering-storm/concepts/combat_7/"
---

# Combat preview and exponential damage

Select a unit and **hover the target**. In the combat preview read both modified strengths, the forecast HP bars and individual modifiers before confirming the attack.

- For an ordinary hit set **Δ = attacker strength − defender strength**. Approximate damage is **30 × e^(0.04 × Δ)** with roughly ±20% variation. Use the relevant ranged or melee value.

- At +10 expect about 45 damage. At +30 expect about 100, roughly 80–120 before HP limits. A full-health target can survive a low roll.

![Expected damage by strength gap · −10 → 20 · 0 → 30 · +10 → 45 · +20 → 67 · +30 → 100](./assets/combat-strength.svg)

- For ordinary melee retaliation reverse the difference. Ranged attacks normally avoid immediate retaliation. Check reduced strength on damaged units before comparing the numbers.

- The defender can get **+3 Hills** and **+3 Woods or Rainforest** together for +6. A melee attack across a river normally suffers −5. Preview from a different edge to see the change.

- After **Military Tradition**, each additional eligible friendly unit beside the melee target gives +2 flanking. Each eligible ally beside the defender gives +2 support against melee. Count around the relevant tile.
