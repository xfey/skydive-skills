---
name: lol-recipe
title: "Recipe trees and remaining purchase cost"
description: "Follow component branches and calculate how much gold the finished item still requires."
app: league-of-legends
app_name: "League of Legends"
app_version: "Live"
category: games
lang: en
os: [macos, windows]
tags: ["Shop & Gold","Recipe tree","Builds Into","Components","Combine fee"]
sources:
  - title: "Shop · League of Legends Wiki"
    url: "https://wiki.leagueoflegends.com/en-us/Shop"
  - title: "Item · League of Legends Wiki"
    url: "https://wiki.leagueoflegends.com/en-us/Item"
---

# Recipe trees and remaining purchase cost

Follow component branches and calculate how much gold the finished item still requires.

1. Press **P**, then single-click a finished item in the catalog. Its right-side tree places the result above components. Follow a branch downward to see cheaper parts.

2. Click a component to inspect it. The **Builds Into** strip above the tree shows compatible upgrades. Select the intended parent there to return to its recipe.

![Finished item · Owned ✓ · Missing · Combine cost · Due = missing + fee](./assets/recipe.svg)

3. Owned parts reduce the displayed remaining price automatically. Each copy pays for one matching node. A completed intermediate part already includes its subcomponents.

4. **Remaining cost = total price − value of consumed parts**. If every component is present, only the combine fee remains. Missing pieces can be bought with the final click.

5. In shop range, right-click the desired node or select it and click **Purchase**. Matching components disappear into the result. A separate loose component needs a free slot.
