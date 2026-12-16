---
name: miro-jira-dependencies
title: "Draft and synced Jira dependencies"
description: "Distinguish a proposed relationship on the board from an issue link saved in Jira."
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Dependencies", "Miro draft", "Save to Jira", "Filter links"]
sources:
  - title: "Dependencies for Jira"
    url: "https://help.miro.com/hc/en-us/articles/10649083010834-Dependencies-for-Jira"
  - title: "Jira Cards"
    url: "https://help.miro.com/hc/en-us/articles/360017572434-Jira-Cards"
---

# Draft and synced Jira dependencies

Distinguish a proposed relationship on the board from an issue link saved in Jira.

1. On Business or Enterprise open `Tools, Media and Integrations → Dependencies`. The panel reveals the dependency overlay between Jira Cards on the canvas or Planner.

2. Choose `New dependency → First card`. Search for an issue, choose a `Dependency type` supported by this Jira instance and select `Second card`.

3. For `blocks`, put the blocker first. `Save draft` stores a dotted proposal in Miro. `Save to Jira` writes the issue link and shows a solid line. Color identifies the relationship type.

![Miro draft · Save to Jira · Filter links](./assets/diagram.svg)

4. Open `Filter` to narrow by `Dependency type` and `Sync status`. Set `Show lines → Always` for all active links or `On selection` for a smaller subset.

5. Click the edit icon beside a draft to change either card or the link type before publishing. Closing the panel hides the overlay without deleting the Jira relationship.
