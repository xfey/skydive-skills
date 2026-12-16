---
name: github-web-security-advisories
title: "Draft and publish security advisories"
description: "Record affected versions, coordinate credit and request a CVE before publication."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Advisories", "CVE", "Publish advisory"]
sources:
  - title: "GitHub Docs · Creating a repository security advisory"
    url: "https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/fix-reported-vulnerabilities/create-repository-advisory"
  - title: "GitHub Docs · Publishing a repository security advisory"
    url: "https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/fix-reported-vulnerabilities/publish-repository-advisory"
---

# Draft and publish security advisories

1. In a public repository select **Security and quality → Advisories → New draft security advisory** or open an accepted report’s draft.

2. Enter the ecosystem, package and affected version range. Include the first patched version when available so dependents can identify an upgrade.

3. Under **CVE identifier** supply an existing ID or choose to request one later. Add severity, description and remediation information.

![Draft → Private coordination · Request CVE → Optional identifier · Publish advisory → Public disclosure](./assets/security-advisories.svg)

4. Add contributors and credit types under **Credits**, then **Create draft security advisory**. Accepted credits become visible on publication.

5. If you chose **Request CVE ID later**, the draft displays **Request CVE** in place of the publish button. Complete that step before publishing.

6. Finish work in any temporary private fork first. **Publish advisory** discloses the advisory and deletes that temporary fork.
