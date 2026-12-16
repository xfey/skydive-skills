---
name: github-web-codeowners
title: "CODEOWNERS precedence and review requests"
description: "Route reviews by path and distinguish automatic requests from required approval."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["CODEOWNERS", "Reviewers", "Branch protection"]
sources:
  - title: "GitHub Docs · About code owners"
    url: "https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners"
  - title: "GitHub Docs · Changing the stage of a pull request"
    url: "https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/changing-the-stage-of-a-pull-request"
---

# CODEOWNERS precedence and review requests

1. Use **Code → Add file → Create new file** to propose `.github/CODEOWNERS`. GitHub reads the first file found in `.github/`, the root, then `docs/`.

2. Start with `* @ORG/core` and put `/docs/ @ORG/docs` below it. Patterns are case-sensitive and the last matching line wins.

3. List co-owners on the same line. Users need write access and teams must be visible with explicit write access.

![* @ORG/core → Default · /docs/ @ORG/docs → Later match · /docs/api.md → Docs team only](./assets/codeowners.svg)

4. Use **Commit changes** and land the file on the PR’s base branch. Open the file on GitHub to see invalid lines highlighted.

5. Matching owners receive requests on a ready PR or when a draft becomes **Ready for review**. A fork PR targeting upstream uses upstream’s base file.

6. Enable **Require review from Code Owners** in the target branch rule to enforce approval. One of several owners on the same pattern can satisfy that pattern.
