---
name: github-web-merge-queue
title: "Merge queue order and combined checks"
description: "Follow a queued pull request through checks against the latest base and earlier entries."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Merge queue", "Merge when ready", "merge_group"]
sources:
  - title: "GitHub Docs · Merging a pull request with a merge queue"
    url: "https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request-with-a-merge-queue"
  - title: "GitHub Docs · Managing a merge queue"
    url: "https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue"
---

# Merge queue order and combined checks

1. For a branch with **Require merge queue**, open the PR merge box and choose **Merge when ready → Confirm merge when ready**.

2. Before entry requirements pass, the PR waits in auto-merge. **Disable auto-merge** cancels that waiting state.

3. Follow the **merge queue** link near the bottom of the timeline to inspect position and checks.

![Base + PR 1 → First group · Base + PR 1 + PR 2 → Second group · Checks pass → Merge in order](./assets/merge-queue.svg)

4. GitHub tests temporary groups containing the latest base and queued changes ahead. A green check on the original PR alone is insufficient.

5. Required Actions workflows must report checks for `merge_group`. Missing results can time out. A failed entry may be removed and later groups rebuilt.

6. Choose **Remove from queue** to withdraw a queued PR. The queue’s configured merge method applies to successful groups.
