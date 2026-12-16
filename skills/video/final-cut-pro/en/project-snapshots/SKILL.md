---
name: final-cut-pro-project-snapshots
title: "Project snapshots and independent versions"
description: "Choose how a project copy responds to later compound or multicam edits."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Snapshot", "project settings", "multicam"]
sources:
  - title: "Apple · Duplicate projects and clips"
    url: "https://support.apple.com/guide/final-cut-pro/duplicate-projects-and-clips-verfd45ffa45/mac"
  - title: "Apple · Modify a project’s settings"
    url: "https://support.apple.com/guide/final-cut-pro/modify-a-projects-settings-ver4353c0d3/mac"
  - title: "Apple · Create square or vertical versions of a project"
    url: "https://support.apple.com/guide/final-cut-pro/create-square-vertical-versions-a-project-ver8bad7adc6/mac"
---

# Project snapshots and independent versions

A snapshot embeds copies of the parent clips referenced by the project. Source media remains shared.

1. Select the project in the browser. Press **⌘D** for a duplicate that keeps references to the same parent clips.

2. Open a shared compound clip and edit its contents. All instances referencing that parent reflect the edit, including those in ordinary duplicates.

![Parent clip references · Original / Duplicate / Snapshot / Shared parent / Embedded copy](./assets/diagram.svg)

3. Before revising the parent choose `Edit > Snapshot Project` (**⇧⌘D**). Rename the resulting project to distinguish the frozen parent versions.

4. For a format variant choose `Edit > Duplicate Project As`. Select the new frame size and use Smart Conform for a different aspect ratio.

5. Press **⌘J** for project properties. Set frame rate before adding footage. For a different rate after editing, paste the sequence into a new project at that rate.
