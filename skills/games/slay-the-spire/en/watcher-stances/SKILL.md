---
name: slay-the-spire-watcher-stances
title: "Watcher stance changes and Energy timing"
description: "Calculate Calm exits, Wrath exposure and ten-Mantra Divinity turns."
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Watcher", "Calm", "Wrath", "Divinity", "Mantra"]
sources:
  - {title: "Slay the Spire Wiki · Calm", url: "https://slay-the-spire.fandom.com/wiki/Calm"}
  - {title: "Slay the Spire Wiki · Wrath", url: "https://slay-the-spire.fandom.com/wiki/Wrath"}
  - {title: "Slay the Spire Wiki · Divinity", url: "https://slay-the-spire.fandom.com/wiki/Divinity"}
  - {title: "Slay the Spire Wiki · Mantra", url: "https://slay-the-spire.fandom.com/wiki/Mantra"}
  - {title: "Slay the Spire Wiki · Eruption", url: "https://slay-the-spire.fandom.com/wiki/Eruption"}
---

# Watcher stance changes and Energy timing

Check Watcher’s stance aura and the attack numbers above enemies. Only one stance is active. Changing directly between two stances exits the first and enters the second.

- **Calm** grants 2 Energy on exit. Entering Calm or entering it again gives no immediate Energy. Vigilance gains Block and enters Calm.

- **Wrath** doubles attack damage dealt and taken. Eruption deals its hit before entering Wrath. Recheck intents after it resolves. Block and Poison stay at normal values.

![Calm Exit +2 Energy · Wrath Deal ×2 · take ×2 · Neutral Normal attacks · Divinity Enter +3 · deal ×3](./assets/watcher-stances.svg)

- From Calm at 3 Energy, Eruption+ costs 1 then exiting Calm grants 2, leaving 4. Reserve the cost of Vigilance or an Empty card if enemies survive.

- At **10 Mantra**, spend ten to enter Divinity, gain 3 Energy and triple outgoing attack damage. From Calm the exit and entry gains total 5. Surplus Mantra remains.

- Divinity expires at the next turn start. Wrath and Calm persist until changed. Returning to neutral removes Wrath’s incoming multiplier before the enemy acts.
