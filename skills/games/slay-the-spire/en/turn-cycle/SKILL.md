---
name: slay-the-spire-turn-cycle
title: "Turn cycle and automatic effects"
description: "Track the Energy refill, draw, hand cleanup and enemy actions around End Turn."
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Energy", "Draw", "End Turn"]
sources:
  - title: "Slay the Spire Wiki · Energy"
    url: "https://slay-the-spire.fandom.com/wiki/Energy"
  - title: "Slay the Spire Wiki · Retain"
    url: "https://slay-the-spire.fandom.com/wiki/Retain"
  - title: "Slay the Spire Wiki · Orbs"
    url: "https://slay-the-spire.fandom.com/wiki/Orbs"
---

# Turn cycle and automatic effects

Read the lower-left Energy orb and hand after start-of-turn effects resolve. The baseline is **3 Energy and 5 new cards** each turn. Opening relics can change turn one.

- At the turn boundary ordinary Block expires. Relics, Powers and orbs with start triggers can queue actions around Energy recharge and draw. An explicit extra draw happens in addition to the normal draw.

- During play, cards spend their displayed costs. Resolve any required targets or card choices. Potions normally spend no Energy. Ice Cream carries unused Energy into the next turn.

![Start Triggers · Refill 3 Energy · Draw 5 cards · Play Use cards · End Cleanup · Enemies Left → right](./assets/turn-cycle.svg)

- **End Turn** (`E`) starts automatic effects. Metallicize, end-turn orb passives and Powers such as Omega resolve according to their text. Plasma pays at turn start.

- Account for Burn damage, Ethereal exhaust and Retain choices before projecting the next hand. Ordinary leftovers go to discard. Automatic cleanup does not trigger manual discard bonuses.

- Living enemies normally act from left to right. Poison ticks before its owner acts. An earlier buff, debuff or death can change what a later enemy actually does.
