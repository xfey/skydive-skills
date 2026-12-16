---
name: miro-dependencies
title: "Blocking relationships in Tables and Timelines"
description: "Trace predecessors and successors in both views without assuming automatic rescheduling."
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Dependencies", "Blocked by", "Blocking", "Timeline link"]
sources:
  - title: "Tables"
    url: "https://help.miro.com/hc/en-us/articles/22760922335506-Tables"
  - title: "Timeline"
    url: "https://help.miro.com/hc/en-us/articles/20185235301650-Timeline"
---

# Blocking relationships in Tables and Timelines

Trace predecessors and successors in both views without assuming automatic rescheduling.

1. In a Business or Enterprise Table click the far-right `+` → `Blocked by` or `Blocking`. Name the relation field and choose `Create`.

2. For a sequence A → B, choose A in B’s `Blocked by` cell. The reverse reading is B in A’s `Blocking` field. Multiple predecessors and successors are allowed.

3. Select records from the cell dropdown and click outside to save. In Timeline hover over a bar and drag a connection point onto another bar to draw the dependency.

![Blocked by · Blocking · Timeline link](./assets/diagram.svg)

4. The corresponding fields are created across views. If the link appears only in Timeline, choose `Hide fields` (eye) and deselect `Blocked by`.

5. Linked records keep their dates when a predecessor moves. Adjust the downstream bars manually. These native relations exclude Jira-synced and other third-party records.
