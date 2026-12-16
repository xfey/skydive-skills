---
name: github-web-ruleset-targets
title: "Branch and tag ruleset targets and bypass lists"
description: "Match refs by pattern, select enforcement and limit exceptions to specific actors."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Rulesets", "Branch", "Tag", "Bypass list"]
sources:
  - title: "GitHub Docs · About rulesets"
    url: "https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets"
  - title: "GitHub Docs · Creating rulesets for a repository"
    url: "https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository"
  - title: "GitHub Docs · Managing rulesets for a repository"
    url: "https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/managing-rulesets-for-a-repository"
---

# Branch and tag ruleset targets and bypass lists

1. In repository **Settings → Rules → Rulesets → New ruleset**, select **New branch ruleset** or **New tag ruleset**. Give it a descriptive name.

2. Under **Target branches** or **Target tags** use **Add a target** to include refs, then add exclusions. The default branch target follows the configured default.

3. Patterns use fnmatch. `release/*` matches one level, while `release/**/*` can reach deeper paths. For release tags try `v*`.

![release/* → Include pattern · release/test → Exclude exact name · release/v1 → Rules apply](./assets/ruleset-targets.svg)

4. Use **Bypass list → Add bypass** to choose an eligible role, team or app. Bypass applies to this ruleset, so other matching rules still matter.

5. For branches, **For pull requests only** retains a PR record and excludes direct pushes from that exception. **Always allow** also permits direct bypass.

6. Select rules, then **Disabled** to store without enforcement or **Active** to enforce on **Create**. **Evaluate**, where offered, records effects without blocking.
