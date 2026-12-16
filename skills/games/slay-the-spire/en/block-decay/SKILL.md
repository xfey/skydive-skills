---
name: slay-the-spire-block-decay
title: "Block gain, retention and decay"
description: "Calculate card Block under Frail and compare three ways to carry a shield across turns."
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Block", "Dexterity", "Frail", "Barricade"]
sources:
  - title: "Slay the Spire Wiki · Block"
    url: "https://slay-the-spire.fandom.com/wiki/Block"
  - title: "Slay the Spire Wiki · Frail"
    url: "https://slay-the-spire.fandom.com/wiki/Frail"
  - title: "Slay the Spire Wiki · Calipers"
    url: "https://slay-the-spire.fandom.com/wiki/Calipers"
---

# Block gain, retention and decay

The blue shield by the HP bar absorbs incoming damage point for point, up to **999 Block**. Explicit HP loss such as Offering bypasses it.

- For ordinary card Block add Dexterity, multiply by 0.75 if Frail, then round down to a minimum of zero. A 5-point Defend with 2 Dexterity while Frail gives 5.

- Frost, Metallicize and relic Block ignore both modifiers. Count end-turn gains before comparing the shield with enemy intentions.

![Before turn start 28 Block · Default 0 · Calipers 28 − 15 = 13 · Blur 28 for this transition · Barricade All remaining Block](./assets/block-decay.svg)

- Normally all remaining Block vanishes at your next turn start. **Calipers** loses only 15, so 28 left after attacks becomes 13.

- **Blur** protects the balance for one transition per stack. **Barricade** protects it every turn this combat. Either prevents Calipers loss while active.

- A delayed grant such as Dodge and Roll adds new Block next turn. It leaves the old balance subject to the usual decay.
