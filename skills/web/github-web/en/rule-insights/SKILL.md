---
name: github-web-rule-insights
title: "Rule Insights and individual rule runs"
description: "Trace an operation to the precise rule that failed or used an exception."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Rules", "Insights", "View rule runs"]
sources:
  - title: "GitHub Docs · Managing rulesets for a repository"
    url: "https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/managing-rulesets-for-a-repository"
  - title: "GitHub Docs · About rulesets"
    url: "https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets"
---

# Rule Insights and individual rule runs

1. Go to **Settings → Rules → Insights** for the repository. **Rule Insights** displays a timeline of actions evaluated by rulesets.

2. Use the top menus to filter by ruleset, branch, actor and time period. Start with the branch and approximate time if several rulesets overlap.

3. Select the matching action’s **View rule runs** control and expand the ruleset name to inspect each requirement.

![Filter → Actor and branch · View rule runs → One action · Expand ruleset → Individual results](./assets/rule-insights.svg)

4. A failed requirement can block an operation when active. An evaluation-only failure records what would have failed without enforcing it.

5. A bypass result means an allowed exception was used. Check the actor against that ruleset’s **Bypass list** and mode.

6. Review every matching ruleset and any branch protection. Requirements combine, so one successful rule run cannot establish that a merge is allowed.
