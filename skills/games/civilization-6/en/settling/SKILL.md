---
name: civ6-settling
title: "Founding distance, water and center yields"
description: "Count the gap between centers and predict which yields survive founding."
app: civilization-6
app_name: "Civilization VI"
app_version: "Gathering Storm"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Settler", "Housing", "Fresh Water", "City Center"]
sources:
  - title: "Civilopedia · Where to Construct Cities"
    url: "https://www.civilopedia.net/en-US/gathering-storm/concepts/cities_3/"
  - title: "Civilopedia · Water"
    url: "https://www.civilopedia.net/en-US/gathering-storm/concepts/cities_15/"
---

# Founding distance, water and center yields

Select a **Settler → Found City** on its current tile. Before committing, open **4 → Settler** and toggle **G** for edges and **Y** for yields.

- On one landmass leave **three intervening tiles**, center distance at least four. Separate landmasses can allow distance three. Check the blocked red overlay even across narrow channels.

- A river edge, lake or oasis gives +3 Housing over the base 2. Coast alone gives +1. A river mouth uses the better value. The Palace adds another 1 in the capital.

![Housing before buildings · Three intervening tiles · distance 4 · Fresh water  +3  →  5 Housing · Coast only  +1  →  3 Housing · Dry  +0  →  2 Housing](./assets/settling.svg)

- Founding normally clears Woods, Rainforest and Marsh without a harvest. Calculate the underlying tile first, then raise Food to at least **2** and Production to at least **1** independently.

- A bare Plains Hill keeps 2 Production and reaches 2 Food. A flat Grassland with Woods loses the feature and ends at 2 Food and 1 Production without other modifiers.

- A Luxury Resource under the center connects automatically. A Strategic Resource starts supplying the empire once revealed. Keep the resource’s inherent yields and omit any hypothetical improvement bonus.
