---
name: github-web-compare
title: "Compare branches, commits and forks"
description: "Choose a merge-base diff or an endpoint comparison and identify the receiving branch."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Compare", "base", "head", "Across forks"]
sources:
  - title: "GitHub Docs · Comparing commits"
    url: "https://docs.github.com/en/pull-requests/how-tos/commit-changes/comparing-commits"
  - title: "GitHub Docs · Branches"
    url: "https://docs.github.com/en/pull-requests/reference/branches"
---

# Compare branches, commits and forks

1. Use **Pull requests → New pull request** or append `/compare` to the repository URL. Set **base** to the destination and **compare** to the source.

2. `/compare/main...topic` shows changes from the common merge base to the tip of `topic`. Pull requests use this three-dot comparison.

3. Use `/compare/main..topic` to compare the two current file trees directly. Changes made only on `main` can appear reversed.

![Three dots compare A to C. Two dots compare B to C.](./assets/compare.svg)

4. Substitute tags or commit SHAs for branch names to compare fixed versions. For five commits of context use `/compare/SHA~5...SHA`, replacing both SHA placeholders.

5. Click **compare across forks**. Choose **base repository** and **base**, then **head repository** and **compare** within the same fork network.

6. For an owner-qualified source use `/compare/main...OWNER:topic`. Inspect the commit list and file diff before opening the pull request.
