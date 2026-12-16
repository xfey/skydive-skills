---
name: github-web-review-threads
title: "Resolve and revisit review conversations"
description: "Distinguish an obsolete line anchor from a completed review thread."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Conversations", "Outdated", "Resolve conversation"]
sources:
  - title: "GitHub Docs · Commenting on a pull request"
    url: "https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/commenting-on-a-pull-request"
  - title: "GitHub Docs · About protected branches"
    url: "https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches"
---

# Resolve and revisit review conversations

1. Open **Files changed → Conversations** to locate unresolved, resolved and outdated threads across files.

2. Select a thread to jump to its diff. Expand collapsed replies before comparing the suggested change with current code.

3. **Outdated** means a later change affected the original diff context. The underlying question can still be open.

![Unresolved → Follow-up needed · Outdated → Original lines changed · Resolved → Thread closed](./assets/review-threads.svg)

4. Reply in the thread to preserve its context. The PR author or someone with write access can click **Resolve conversation**.

5. The thread collapses. Expand it and use **Unresolve conversation** if the concern returns.

6. **Require conversation resolution before merging** checks open threads separately from approval counts. Resolving a thread leaves review votes unchanged.
