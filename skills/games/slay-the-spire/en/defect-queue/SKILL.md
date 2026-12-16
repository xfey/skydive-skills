---
name: slay-the-spire-defect-queue
title: "Defect orb slots and rightmost Evoke"
description: "Predict which orb leaves a full queue and distinguish Loop, Dualcast and Recursion."
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Defect", "Channel", "Evoke", "Loop", "Recursion"]
sources:
  - {title: "Slay the Spire Wiki · Orbs", url: "https://slay-the-spire.fandom.com/wiki/Orbs"}
  - {title: "Slay the Spire Wiki · Orb Slots", url: "https://slay-the-spire.fandom.com/wiki/Orb_Slots"}
  - {title: "Slay the Spire Wiki · Dualcast", url: "https://slay-the-spire.fandom.com/wiki/Dualcast"}
  - {title: "Slay the Spire Wiki · Recursion", url: "https://slay-the-spire.fandom.com/wiki/Recursion"}
  - {title: "Slay the Spire Wiki · Loop", url: "https://slay-the-spire.fandom.com/wiki/Loop"}
---

# Defect orb slots and rightmost Evoke

Read the arc above Defect from the **rightmost occupied slot**. This is the next orb to Evoke. The default is three slots and Cracked Core channels one Lightning at combat start.

- Channel fills the rightmost empty slot. When full, the rightmost orb Evokes, the others shift right and the incoming orb takes the leftmost slot.

- With Dark, Frost, Lightning from left to right, channeling Plasma immediately discharges Lightning. Frost becomes next. No extra button is needed.

![Before Full queue · Dark Newest · Frost Middle · Lightning First · After Add Plasma · Plasma Newest · Dark Middle · Frost First](./assets/defect-queue.svg)

- **Dualcast** Evokes the same front orb twice and removes that one orb. **Recursion** Evokes it once and channels a copy, preserving a Dark orb’s stored damage.

- **Loop** triggers the rightmost passive at turn start without removing the orb. End-turn passives resolve right to left. Check which orb will lead after the last card.

- Adding slots postpones overflow. Removing a filled slot loses its orb without Evoking it. At zero slots Channel fails. The slot cap is ten.
