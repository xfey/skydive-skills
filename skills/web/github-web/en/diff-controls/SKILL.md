---
name: github-web-diff-controls
title: "Diff layout, file filters and review progress"
description: "Reduce whitespace noise, inspect one commit and track unread files."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Files changed", "Split", "Unified", "Viewed", "Hide whitespace"]
sources:
  - title: "GitHub Docs · Reviewing proposed changes in a pull request"
    url: "https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request"
  - title: "GitHub Docs · Commenting on a pull request"
    url: "https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/commenting-on-a-pull-request"
---

# Diff layout, file filters and review progress

1. Open **Pull requests → PR → Files changed → ⚙**. **Unified** interleaves removals and additions. **Split** puts old content left and new content right.

2. Enable **Hide whitespace** or append `?w=1` to the diff URL (`&w=1` after existing parameters). Layout carries across PRs. Whitespace settings apply to this PR, so restore them to check indentation.

3. Toggle the file tree and click a path to jump. Open **File filter** to select an extension such as `.ts` or hide viewed files.

![Unified → One stream · Split → Old and new · Viewed → Collapses file](./assets/diff-controls.svg)

4. Open **Changes from all commits** when shown and select one commit, or open **Commits → SHA**. Return to **Files changed** for the combined diff.

5. Check **Viewed** in a file header to collapse it. The progress indicator counts files for your review.

6. A later edit clears that file’s checkmark. Clear filters before relying on the remaining count. Marking files viewed sends no approval.
