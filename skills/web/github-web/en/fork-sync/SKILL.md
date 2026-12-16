---
name: github-web-fork-sync
title: "Sync a fork and propose changes upstream"
description: "Distinguish incoming upstream commits from a pull request back to the parent."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sync fork", "Update branch", "Upstream", "Allow edits"]
sources:
  - title: "GitHub Docs · Syncing a fork"
    url: "https://docs.github.com/en/pull-requests/how-tos/work-with-forks/syncing-a-fork"
  - title: "GitHub Docs · Creating a pull request from a fork"
    url: "https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request-from-a-fork"
---

# Sync a fork and propose changes upstream

1. On the fork’s **Code** tab choose the branch to update. Open **Sync fork** above the file list and inspect the incoming upstream commits.

2. Click **Update branch** to bring changes into the fork. If conflicts prevent syncing, GitHub offers a pull request to reconcile them.

3. For the opposite direction open **Pull requests → New pull request → compare across forks** on the upstream repository.

![Sync brings upstream changes into the fork. A contribution goes back to upstream.](./assets/fork-sync.svg)

4. Set **base repository** and **base** to upstream and its target branch. Set **head repository** and **compare** to your fork and topic branch.

5. On a personal fork **Allow edits from maintainers** lets upstream maintainers change the PR branch. Read the additional workflow permission prompt if present.

6. Inspect the comparison and choose **Create pull request**. Further changes to the same head branch update that PR.
