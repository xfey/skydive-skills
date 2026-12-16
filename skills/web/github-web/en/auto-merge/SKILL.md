---
name: github-web-auto-merge
title: "Auto-merge while reviews or checks are pending"
description: "Schedule a merge when branch requirements pass and recognize cancellation triggers."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Auto-merge", "Required checks", "Disable auto-merge"]
sources:
  - title: "GitHub Docs · Automatically merging a pull request"
    url: "https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/automatically-merging-a-pull-request"
  - title: "GitHub Docs · Managing auto-merge for pull requests in your repository"
    url: "https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-auto-merge-for-pull-requests-in-your-repository"
---

# Auto-merge while reviews or checks are pending

1. An administrator enables **Settings → General → Pull Requests → Allow auto-merge**. Users with write access then opt in per pull request.

2. Open the merge box in **Conversation**. The option appears for a PR that cannot merge immediately, for example while required checks run.

3. Use the dropdown to choose an allowed method. Click **Enable auto-merge** and edit the commit message if offered.

![Enable auto-merge → Select method · Pending → Reviews and checks · Merge → Requirements met](./assets/auto-merge.svg)

4. Click **Confirm auto-merge**. Required reviews and status checks still apply. A failed check keeps the PR waiting.

5. GitHub disables auto-merge if someone without write access pushes changes or switches the base branch. Recheck the merge box after fork updates.

6. The PR author or someone with write access can click **Disable auto-merge** to stop waiting without closing the PR.
