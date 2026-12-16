---
name: lol-damage
title: "Damage types, resistances and penetration"
description: "Read physical, magic and true damage against the target’s effective defenses."
app: league-of-legends
app_name: "League of Legends"
app_version: "Live"
category: games
lang: en
os: [macos, windows]
tags: ["Combat","Armor","Magic resistance","Lethality","True damage"]
sources:
  - title: "Damage · League of Legends Wiki"
    url: "https://wiki.leagueoflegends.com/en-us/Damage"
  - title: "Armor penetration · League of Legends Wiki"
    url: "https://wiki.leagueoflegends.com/en-us/Armor_penetration"
  - title: "Magic penetration · League of Legends Wiki"
    url: "https://wiki.leagueoflegends.com/en-us/Magic_penetration"
---

# Damage types, resistances and penetration

Read physical, magic and true damage against the target’s effective defenses.

1. Hold **C** for your stats and left-click a visible enemy to inspect their defenses. Read the damage type in the ability tooltip. The scaling stat alone cannot identify it.

2. **Physical** damage checks armor. **Magic** damage checks magic resistance (MR). **True** damage bypasses both, though a general shield can absorb it.

![Physical · Armor → armor penetration · Magic · MR → magic penetration · True · Bypasses both resistances](./assets/damage.svg)

3. For nonnegative effective resistance, multiply incoming damage by **100 / (100 + resistance)** before other modifiers. At 100 effective armor, 200 physical becomes 100.

4. Resistance reduction changes the target’s stat for relevant attackers. Penetration changes what the individual damage dealer ignores. Resolve reductions before penetration.

5. For ordinary penetration, apply percentage first, then flat penetration. **Lethality** supplies flat armor penetration. Magic penetration has its own percentage and flat values.
