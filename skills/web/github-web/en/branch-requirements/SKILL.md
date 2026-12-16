---
name: github-web-branch-requirements
title: "Required checks, signatures and linear history"
description: "Combine review gates with checks and understand which merge methods remain available."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Status checks", "Require signed commits", "Linear history", "Force pushes"]
sources:
  - title: "GitHub Docs · Available rules for rulesets"
    url: "https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets"
  - title: "GitHub Docs · Creating rulesets for a repository"
    url: "https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository"
  - title: "GitHub Docs · About merge methods on GitHub"
    url: "https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github"
---

# Required checks, signatures and linear history

1. Open **Settings → Rules → Rulesets** and select a branch ruleset. Under **Require a pull request before merging** set approval count and review options.

2. Select **Require status checks to pass before merging**. Search for check names, select results and click **Add selected status checks**. Pin the expected app where available.

3. **Require branches to be up to date before merging** adds a latest-base requirement. Without it the named checks still apply, even on an older base.

![Status checks → Named results required · Signed commits → Verify signatures · Linear history → Squash or rebase](./assets/branch-requirements.svg)

4. **Require signed commits** checks verified signatures on applicable commits. Open the badge beside each commit under **Commits** to inspect its signature.

5. **Require linear history** excludes merge commits. Enable squash or rebase under **Settings → General → Pull Requests** so a compatible method exists.

6. **Block force pushes** stops history rewrites. **Restrict deletions** separately protects the ref from deletion. Click **Save changes**.
