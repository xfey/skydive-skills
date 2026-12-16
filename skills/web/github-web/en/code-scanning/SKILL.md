---
name: github-web-code-scanning
title: "Code scanning paths and alert resolution"
description: "Interpret a finding by branch and distinguish a verified fix from a dismissal."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Code scanning", "CodeQL", "Show paths", "Dismiss alert"]
sources:
  - title: "GitHub Docs · Assessing code scanning alerts for your repository"
    url: "https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/assess-alerts"
  - title: "GitHub Docs · Resolving code scanning alerts"
    url: "https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/resolve-alerts"
---

# Code scanning paths and alert resolution

1. Open **Security and quality → Code scanning**. Filter the list by branch, tool or severity and click an alert title.

2. Read the rule description and highlighted source location. Expand **Show more** on CodeQL findings for remediation guidance.

3. For data-flow findings click **Show paths** and step through the reported locations from source to sink. Check whether more than one path is listed.

![Finding → Rule and location · Show paths → Data flow · Rescan → Check fix](./assets/code-scanning.svg)

4. In **Affected branches** select a branch to inspect the analysis configurations reporting the alert. A finding may be fixed on one branch and open on another.

5. After a correction, wait for the relevant configuration to analyze the updated branch. A fixed status depends on fresh analysis of the affected code.

6. For an inapplicable result use **Dismiss alert**, select the reason and record context. Dismissal applies across branches and can require approval.
