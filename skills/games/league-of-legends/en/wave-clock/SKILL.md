---
name: lol-wave-clock
title: "Wave clock and cannon identification"
description: "Predict reinforcements from the spawn clock and identify wave composition."
app: league-of-legends
app_name: "League of Legends"
app_version: "Live"
category: games
lang: en
os: [macos, windows]
tags: ["Lanes","Minion wave","Spawn timer","Cannon minion"]
sources:
  - title: "Minion · League of Legends Wiki"
    url: "https://wiki.leagueoflegends.com/en-us/Minion"
  - title: "Lanes · League of Legends Wiki"
    url: "https://wiki.leagueoflegends.com/en-us/Lane"
---

# Wave clock and cannon identification

Predict reinforcements from the spawn clock and identify wave composition.

1. Read the top-right match clock. Standard Rift minions first leave each Nexus at **0:30**, then every **30 seconds** early. Arrival at the lane meeting point comes later.

2. Trace your incoming wave on the minimap to estimate enemy reinforcements on the opposite side. The shorter mid route meets before side lanes.

![00:30 · First wave · 01:30 · First cannon · 14:00 · 25 s interval · 30:00 · 20 s interval](./assets/wave-clock.svg)

3. An ordinary early wave has three melee and three caster minions. The first siege minion appears between the groups on **wave three**, spawned at 1:30.

4. Cannon waves initially come every third wave, then more often. Count the larger siege model directly when planning a crash because later waves also change infantry counts.

5. The spawn interval shortens to **25 seconds at 14:00** and **20 seconds after 30:00**. A later recall or roam therefore costs more waves for the same time away.
