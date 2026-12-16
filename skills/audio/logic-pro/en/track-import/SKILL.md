---
name: logic-pro-track-import
title: "Track Import columns and bus remapping"
description: "Transfer a mix setup, selected regions or automation between projects while resolving bus number conflicts."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Track Import", "Keep Bus Number", "Routing"]
sources:
  - title: "Apple · Logic Pro · Import data and settings from other projects"
    url: "https://support.apple.com/guide/logicpro/import-data-and-settings-from-other-projects-lgcpce085447/mac"
  - title: "Apple · Logic Pro · Manage project assets"
    url: "https://support.apple.com/guide/logicpro/manage-project-assets-lgcpce0d70e7/mac"
---

# Track Import columns and bus remapping

Each row represents a source track or channel strip. Each checkbox transfers only one type of data.

1. Choose `File > Import > Logic Projects`, select the source and click `Import`. The All Files Browser opens Track Import. Control-click the table header for hidden columns.

2. Select `Content` for regions and folders or `Cells` for Live Loops. `Automation` transfers track automation separately. **→** checks a row and **←** clears it.

3. `Plug-ins` includes software instruments and effect settings. `I/O` transfers input and output assignments only. `Sends` also brings the destination strips.

![Import destinations](./assets/diagram.svg)

4. Clear `Keep Bus Number` if numbers are already occupied so Logic reassigns imported buses to free numbers.

5. `Add` (**⌘↓**) inserts tracks below the selection. `Replace` works with one source row and replaces the checked data on the selected destination track.
