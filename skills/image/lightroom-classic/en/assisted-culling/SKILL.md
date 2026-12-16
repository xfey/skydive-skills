---
name: lightroom-classic-assisted-culling
title: "Assisted Culling thresholds and Auto-Stack"
description: "Assisted Culling separates focus and expression tests from rejection rules and bulk actions."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Assisted Culling", "Eye Focus", "Auto-Stack", "Flags"]
sources:
  - title: "Select best photos with Assisted Culling"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/organize-photos-in-lightroom-classic/assisted-culling.html"
  - title: "Select best images while importing with Assisted Culling"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/import-photos/assisted-culling-at-import.html"
  - title: "Group your photos into stack"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/organize-photos-in-lightroom-classic/auto-stack.html"
---

# Assisted Culling thresholds and Auto-Stack

**Catalog Settings > Metadata > Assisted Culling** enables analysis. Open Catalog Settings from **Lightroom Classic** (Windows **Edit**). In Library choose a folder or collection.

1. In **Assisted Culling > Select**, raise **Subject Focus** or **Eye Focus** for a stricter cut. The people’s eyes filter excludes frames with no detected eyes.
2. Under **Eyes Open**, include **Can't Tell** for manual review. In **Reject**, set exposure issues, misfires and documents independently.

![Analyze · Focus + eyes · Review → flags](./assets/controls.svg)

3. Use **Review** to inspect each result group before applying **Apply Batch Actions**. Set different flags or ratings per group. At import, review which thumbnails remain checked.
4. **Assisted Culling > Auto-Stack** groups by time or visual similarity. Adjust the slider while watching the group preview, then apply to keep variants together.
