---
name: civ6-movement
title: "Movement costs, rivers and zones of control"
description: "Read reachable hexes and predict stops on rough terrain or beside hostile units."
app: civilization-6
app_name: "Civilization VI"
app_version: "Gathering Storm"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Movement", "Zone of Control", "River", "Roads"]
sources:
  - title: "Civilopedia · Movement Points"
    url: "https://www.civilopedia.net/en-US/gathering-storm/concepts/movement_1/"
  - title: "Civilopedia · Roads"
    url: "https://www.civilopedia.net/en-US/gathering-storm/concepts/movement_2/"
  - title: "Civilopedia · Zone of Control"
    url: "https://www.civilopedia.net/en-US/gathering-storm/concepts/movement_3/"
---

# Movement costs, rivers and zones of control

Select a unit and read **Movement** in the unit panel. Hold the right mouse button over a destination to inspect the path and turn markers before releasing to issue the move.

- Ordinary land movement costs 1 onto open flat terrain. Hills add 1 and Woods or Rainforest add 1. A wooded hill therefore costs 3 without a road or ability.

- A unit with one point left cannot normally enter a two-cost hill. Starting with full movement allows a single move into more expensive passable terrain, exhausting the unit.

![Cost to enter one tile · Flat → 1 · Hill → 2 · Wooded hill → 3](./assets/movement.svg)

- Crossing an unbridged river normally ends movement. Roads lower terrain costs along connected segments. Classical roads and later provide bridges at connected crossings.

- Enemy units exerting **Zone of Control** restrict passage through adjacent tiles. Rivers block projection across the edge. An available attack can remain possible when ordinary movement is blocked.

- Ranged and bombard units generally project no zone without a special ability. Cavalry can ignore enemy zones. Reinspect the path when a newly visible unit changes the proposed endpoint.
