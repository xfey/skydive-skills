---
name: github-web-merge-conflicts
title: "Resolve line conflicts in the web editor"
description: "Edit competing text and understand which branch receives the resolution."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Web editor", "Resolve conflicts", "Commit merge"]
sources:
  - title: "GitHub Docs · Resolving a merge conflict on GitHub"
    url: "https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/resolving-a-merge-conflict-on-github"
---

# Resolve line conflicts in the web editor

1. Open the PR’s **Conversation** tab and click **Resolve conflicts** near the merge box. The editor handles simple competing line changes only.

2. If the button is disabled, the web editor cannot resolve this case. Otherwise select a file under **Conflicting files**.

3. Between `<<<<<<<` and `>>>>>>>`, replace both alternatives and the `=======` divider with the intended final text. Remove all marker lines.

![Base + head → Conflicting lines · Mark as resolved → Per file · Commit merge → Updates head](./assets/merge-conflicts.svg)

4. Handle each block, then click **Mark as resolved**. Repeat for every file listed on the left.

5. Click **Commit merge**. This merges the entire base branch into the head branch. A protected head may require a new branch.

6. Confirm the destination if prompted. Review the refreshed **Files changed** and checks before merging the PR into its base separately.
