---
name: slay-the-spire-attack-math
title: "Attack multipliers and rounding"
description: "Calculate each hit from base damage, Strength, attacker penalties and target modifiers."
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Strength", "Weak", "Vulnerable", "Wrath"]
sources:
  - title: "Slay the Spire Wiki · Strength"
    url: "https://slay-the-spire.fandom.com/wiki/Strength"
  - title: "Slay the Spire Wiki · Weak"
    url: "https://slay-the-spire.fandom.com/wiki/Weak"
  - title: "Slay the Spire Wiki · Vulnerable"
    url: "https://slay-the-spire.fandom.com/wiki/Vulnerable"
  - title: "Slay the Spire Wiki · Wrath"
    url: "https://slay-the-spire.fandom.com/wiki/Wrath"
---

# Attack multipliers and rounding

Aim at the intended enemy to read the modified attack value. Start a manual calculation with the unmodified card in the deck view. Using the aimed value as base counts bonuses twice.

- For ordinary hits use **max(0, floor((base + Strength) × Weak × Vulnerable × stance))**. Use 1 for inactive multipliers. Special cards can change the Strength coefficient.

- Weak on the attacker gives ×0.75. Vulnerable on the defender gives ×1.5. Their stack counts normally extend duration. They do not compound per stack.

![Base + STR 5 + 2 · Weak ×0.75 5.25 · Vulnerable ×1.5 7.875 · Wrath ×2 15.75 · Floor ×3 hits 15 × 3 = 45](./assets/attack-math.svg)

- Wrath doubles attacks dealt and taken. Divinity triples attacks dealt. Keep fractions until the end of each hit. A 5-base attack with +2 Strength and all three illustrated modifiers hits for 15.

- Repeat the rounded hit, then spend remaining Block against each hit in order. Three 15s into 17 Block cost 28 HP if no other effect triggers.

- Paper Phrog changes enemy Vulnerable to ×1.75. Paper Krane changes enemy Weak to ×0.60. Poison, Lightning and Thorns use separate rules.
