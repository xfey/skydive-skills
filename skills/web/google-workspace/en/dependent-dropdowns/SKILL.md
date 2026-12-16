---
name: gws-dependent-dropdowns
title: "Dependent dropdowns with a helper range"
description: "Make a second menu follow a parent selection using FILTER and UNIQUE in worksheet cells."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "Dependent dropdowns", "FILTER"]
sources:
  - title: "Create an in-cell dropdown list"
    url: "https://support.google.com/docs/answer/186103?hl=en"
  - title: "FILTER function"
    url: "https://support.google.com/docs/answer/3093197?hl=en"
  - title: "UNIQUE"
    url: "https://support.google.com/docs/answer/10522653?hl=en"
---

# Dependent dropdowns with a helper range

**Sheets → Data → Data validation → Add rule → Dropdown (from a range)**

- On the same sheet put category names in D2:D100 and corresponding choices in E2:E100. Use one row per valid pair. Reserve A2 and B2 for the menus.

- In G2 enter `=UNIQUE(FILTER(D2:D100,D2:D100<>""))`. Apply the first dropdown to A2 with source `G2:G100`.

- In H2 enter `=IFNA(UNIQUE(FILTER(E2:E100,D2:D100=A2,E2:E100<>"")),"")`. Leave H3:H100 free for expansion.

![A2 → Category · H2:H100 → Matching items · B2 → Child menu](./assets/diagram.svg)

- Apply the second rule to B2. In its range picker enter `H2:H100`. The formula belongs in H2 because the picker expects a range.

- Changing A2 refreshes the list but can leave an old B2 value in place. Clear B2 and reselect. `COUNTIF(H2:H100,B2)` checks membership for a nonempty selection.

- Independent input rows need separate helper areas and child rules. Copying B2 with the same source leaves every menu dependent on A2.
