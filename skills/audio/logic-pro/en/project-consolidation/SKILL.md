---
name: logic-pro-project-consolidation
title: "Project asset consolidation and cleanup"
description: "Copy referenced assets into a portable project and distinguish unused audio, unreferenced files and saved backups."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Consolidate", "Clean Up", "Assets", "Backups"]
sources:
  - title: "Apple · Logic Pro · Manage project assets"
    url: "https://support.apple.com/guide/logicpro/manage-project-assets-lgcpce0d70e7/mac"
  - title: "Apple · Logic Pro · Consolidate assets in a project"
    url: "https://support.apple.com/guide/logicpro/consolidate-assets-in-a-project-lgcpce09b9d8/mac"
  - title: "Apple · Logic Pro · Clean up projects"
    url: "https://support.apple.com/guide/logicpro/clean-up-projects-lgcpce0efc05/mac"
---

# Project asset consolidation and cleanup

Consolidate gathers dependencies. Clean Up removes selected disk files across the project and its alternatives.

1. In `File > Project Settings > Assets` choose which types to copy when saving, including external audio, sampler data and impulse responses.

2. For existing references choose `File > Project Management > Consolidate`. Select asset categories and confirm. Files already inside the project need no second copy.

3. `File > Project Management > Clean Up` lists separate cleanup categories. Unused audio files are known to the Project Audio Browser but unused in every alternative.

![Asset management actions](./assets/diagram.svg)

4. Unreferenced audio files have no reference in any alternative. `Delete Backups` removes the saved backup history for all alternatives while retaining the alternatives themselves.

5. In the final file list clear `Delete` beside any files to keep. Confirmation deletes the checked files from disk. Removing a region alone leaves its source audio in place.
