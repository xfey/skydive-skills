---
name: figma-branch-review
title: "Branch updates, conflict resolution and merge review"
description: "Apply updates from main, resolve conflicting edits and distinguish review, merge and library publication."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [branching, merge, conflicts, review]
sources:
  - title: "Guide to branching"
    url: "https://help.figma.com/hc/en-us/articles/360063144053-Guide-to-branching"
  - title: "Get updates from main files"
    url: "https://help.figma.com/hc/en-us/articles/5665728006423-Get-updates-from-main-files"
  - title: "Request a branch review"
    url: "https://help.figma.com/hc/en-us/articles/5691414603543-Request-a-branch-review"
  - title: "Merge branch into main file"
    url: "https://help.figma.com/hc/en-us/articles/5691189138839-Merge-branch-into-main-file"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Branch updates, conflict resolution and merge review

Branching requires a supported Organization, Enterprise, Government or K–12 Education plan. Use a Full seat and main-file edit rights for the complete workflow.

- From the main file’s name menu choose **Create branch…**. Name the branch. Its changes remain separate from main until merged.

- In the branch name menu, select **Update from main…** to preview all pending updates. You can’t cherry-pick individual updates.

- If prompted, click **Resolve conflicts**. For each conflict choose **Pick main file** or **Pick branch**, then **Next → Apply changes**. To keep parts of both, reapply the missing edit in the branch.

![Updates flow into the branch before reviewed work flows back to main](./assets/branch-review.svg)

- **Review and merge changes…** opens the diff. To request review, add reviewers, click **Request review**, describe the changes and choose **Send to reviewers**.

- **Merge** applies the branch to main and archives the branch. A collaborator with main-file edit rights must merge it. Publish the main library separately to distribute changes. In main, open Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Show version history** to inspect the merge point.
