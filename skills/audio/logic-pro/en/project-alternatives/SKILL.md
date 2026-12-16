---
name: logic-pro-project-alternatives
title: "Project alternatives and saved backups"
description: "Branch a complete arrangement or mix and recover an earlier save within the chosen alternative."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Project Alternatives", "Revert To", "Backups"]
sources:
  - title: "Apple · Logic Pro · Use project alternatives and backups"
    url: "https://support.apple.com/guide/logicpro/use-project-alternatives-and-backups-lgcpa158ef77/mac"
  - title: "Apple · Logic Pro · Manage project assets"
    url: "https://support.apple.com/guide/logicpro/manage-project-assets-lgcpce0d70e7/mac"
---

# Project alternatives and saved backups

Project alternatives share the project’s media pool while retaining separate track layouts, routing and plug-in settings.

1. Save the current version. Choose `File > Project Alternatives > New Alternative` and give the copy a distinguishing name.

2. Change the arrangement or Mixer in the new alternative. Region edits are independent, but destructive edits to a shared source file can affect both versions.

3. Switch using the named entries under `File > Project Alternatives`. The checkmark identifies the open version.

![Shared project audio](./assets/diagram.svg)

4. Use `Edit Alternatives` in that submenu to rename or remove entries. Keep named alternatives for versions you intend to recall.

5. For an earlier save of the active alternative, choose a timestamp under `File > Revert To`. This replaces the current in-memory state.
