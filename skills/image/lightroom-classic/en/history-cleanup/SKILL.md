---
name: lightroom-classic-history-cleanup
title: "History step cleanup and catalog optimization"
description: "History cleanup trims stored edit steps while retaining the current rendering and optionally preserving milestones."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["History", "Catalog Settings", "Optimize Catalog", "Snapshots"]
sources:
  - title: "Develop module options in Photoshop Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/develop-module-options.html"
  - title: "How to back up catalogs in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/manage-catalogs-and-files/back-catalog.html"
  - title: "What's New in Lightroom Classic 16.0, Mobile & Desktop (November 2026)? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/whats-new-in-lightroom-2026-11/"
---

# History step cleanup and catalog optimization

**Develop > History** in 16.0 supports selective cleanup. Right-click an important step and choose **Create Snapshot** before pruning if that state needs to remain accessible.

1. Right-click the cutoff step and choose **Clear History Below This Step**. The selected step and newer entries remain. Removing history leaves the current adjustments in place.
2. For a Grid selection use **Photo > Clear History Steps**. **Clear Develop History Steps Except Last** keeps milestones such as Import and Print. **Clear All History Steps Except Last** removes those too.

![History · Keep milestones · Optimize catalog](./assets/controls.svg)

3. Open **Lightroom Classic > Catalog Settings** (Windows **Edit > Catalog Settings**) **> Metadata > History Step Cleanup**. Choose a schedule, then limit deletions by age or number of recent steps. **Never** disables the schedule.
4. For mistaken manual cleanup immediately use **Cmd+Z** (Windows **Ctrl+Z**). After intentional pruning use **File > Optimize Catalog** to reclaim database space.
