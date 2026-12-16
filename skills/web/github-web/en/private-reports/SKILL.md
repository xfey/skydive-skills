---
name: github-web-private-reports
title: "Private vulnerability reports and triage"
description: "Send a confidential report and move it into a draft advisory without public disclosure."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Private vulnerability reporting", "Report a vulnerability", "Advisories"]
sources:
  - title: "GitHub Docs · Configuring private vulnerability reporting for a repository"
    url: "https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository"
  - title: "GitHub Docs · Privately reporting a security vulnerability"
    url: "https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/report-privately"
  - title: "GitHub Docs · Managing privately reported security vulnerabilities"
    url: "https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/fix-reported-vulnerabilities/manage-vulnerability-reports"
---

# Private vulnerability reports and triage

1. For a public repository open **Settings → Advanced Security → Private vulnerability reporting → Enable**. Publishing `SECURITY.md` alone does not enable this form.

2. Reporters open **Security and quality → Report a vulnerability**. If absent, follow the private contact route in the repository’s security policy.

3. Complete the title, affected package and version information, impact and description. **Submit report** sends the report privately to maintainers.

![Submit report → Private report · Maintainer review → Clarify impact · Accept → Draft advisory](./assets/private-reports.svg)

4. GitHub adds the reporter to the proposed advisory as a collaborator with pending credit. Public Issues would expose the report.

5. Maintainers open **Security and quality → Advisories** under **Reporting** and select the report. Use private comments for clarification.

6. Choose **Accept and open as draft** for an accepted report. This starts private coordination. Publication is a separate action.
