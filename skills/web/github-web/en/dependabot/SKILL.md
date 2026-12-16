---
name: github-web-dependabot
title: "Dependabot alerts and security update PRs"
description: "Find vulnerable dependencies, inspect the patched version and follow an update through merge."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Dependabot alerts", "Security updates", "Vulnerabilities"]
sources:
  - title: "GitHub Docs · Configuring Dependabot alerts"
    url: "https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-dependabot-alerts"
  - title: "GitHub Docs · Configuring Dependabot security updates"
    url: "https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-security-updates"
  - title: "GitHub Docs · Viewing and updating Dependabot alerts"
    url: "https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-dependabot-alerts/view-dependabot-alerts"
---

# Dependabot alerts and security update PRs

1. Under **Settings → Advanced Security**, enable the dependency graph and **Dependabot alerts** where required. **Dependabot security updates** separately enables automated fix PRs.

2. Open **Security and quality → Dependabot → Vulnerabilities**. In the older **Security** layout look for **Dependabot alerts**.

3. Filter by severity or ecosystem. Open an alert to check the manifest, affected range, dependency scope and first patched version.

![Alert → Affected version · Update PR → Patched dependency · Merge → Recheck graph](./assets/dependabot.svg)

4. Follow the linked pull request or select **Create Dependabot security update** when offered. A compatible patched version may not exist.

5. Inspect the manifest and lockfile diff plus required checks. After merging, check **Closed** for a fixed alert once the dependency graph updates.

6. **Dismiss → reason → Dismiss alert** records a decision without changing versions. A dismissed alert can be reopened. A fixed alert cannot.
