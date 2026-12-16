---
name: github-web-merge-methods
title: "Merge commits, squash and rebase"
description: "Predict the base branch history produced by each merge method."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Merge commit", "Squash and merge", "Rebase and merge"]
sources:
  - title: "GitHub Docs · About merge methods on GitHub"
    url: "https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github"
  - title: "GitHub Docs · Merging a pull request"
    url: "https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request"
---

# Merge commits, squash and rebase

1. At the bottom of **Conversation** open the arrow beside the merge button. The repository’s **Settings → General → Pull Requests** controls available methods.

2. **Create a merge commit → Merge pull request** retains the individual branch commits and adds a merge with two parents.

3. **Squash and merge** produces one new base commit. Edit its title and body to represent the complete change.

![Merge → A + B and merge M · Squash → One new S · Rebase → Rewritten A′ and B′](./assets/merge-methods.svg)

4. **Rebase and merge** replays commits individually with new SHAs and no merge commit. Conflicts can make this option unavailable.

5. A linear-history requirement allows squash or rebase. Reusing a long-running head after squash can bring earlier commits back into later PRs.

6. Check the destination and click the matching confirmation, such as **Confirm squash and merge**. A required queue controls the final method itself.
