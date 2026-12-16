---
name: github-web-closing-keywords
title: "Closing keywords and manual PR links"
description: "Link issues to merges on the default branch and remove either kind of link."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Development", "Fixes", "Closes", "Resolves"]
sources:
  - title: "GitHub Docs · Linking a pull request to an issue"
    url: "https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue"
  - title: "GitHub Docs · Filtering and searching issues and pull requests"
    url: "https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/filtering-and-searching-issues-and-pull-requests"
---

# Closing keywords and manual PR links

1. In the pull request description write `Fixes #123`. **Closes** and **Resolves** also work. A comment or plain `#123` mention leaves the issue open.

2. For another repository use `Fixes OWNER/REPO#123`. Repeat the keyword for each issue, for example `Closes #12, fixes #34`.

3. GitHub interprets description keywords when the PR targets the default branch. With auto-closing enabled, merging closes the linked issues.

![Fixes #123 → PR description · Default branch → Merge target · Closed → After merge](./assets/closing-keywords.svg)

4. A keyword in a commit message can close an issue when that commit reaches the default branch without listing the containing PR as linked.

5. With write access open the issue’s **Development** gear, choose a repository and PR, then click **Apply**. Up to ten PRs can link to an issue.

6. Remove manual links in **Development**. To remove a keyword link edit the original PR description and delete the closing phrase.
