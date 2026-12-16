---
name: civ6-housing
title: "Food surplus and Housing thresholds"
description: "Calculate usable growth and distinguish a Housing slowdown from starvation."
app: civilization-6
app_name: "Civilization VI"
app_version: "Gathering Storm"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Housing", "Food", "Growth", "Granary"]
sources:
  - title: "Civilopedia · Growth"
    url: "https://www.civilopedia.net/en-US/gathering-storm/concepts/cities_12/"
  - title: "Civilopedia · Housing"
    url: "https://www.civilopedia.net/en-US/gathering-storm/concepts/cities_14/"
---

# Food surplus and Housing thresholds

Open **city banner → City Details → Growth**. Read population, Housing and surplus Food together. Each citizen normally consumes **2 Food per turn**.

- Subtract consumption before applying growth multipliers. At 6 population, 16 Food yields 4 surplus. A zero balance stalls growth and a deficit drains stored Food.

- Subtract population from Housing. Two or more spare places allow normal growth, one cuts it in half and reaching the cap leaves a quarter.

![Growth from 4 surplus Food · 2+ spare → 4 · 1 spare → 2 · At capacity → 1 · 5 over → 0](./assets/housing.svg)

- With 6 population and 6 Housing, 4 surplus contributes only 1 before other modifiers. At 5 population above Housing even positive surplus stops adding population.

- A **Granary** gives +2 Housing and +1 Food. Two Farms, Pastures, Plantations or Camps normally supply one Housing in total. Check the city’s Housing breakdown after construction.

- For a dry city compare an Aqueduct with a Neighborhood. An Aqueduct brings base water Housing to 6, while a Breathtaking Neighborhood supplies 6 additional Housing of its own.
