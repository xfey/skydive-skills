---
name: github-web-push-protection
title: "Push protection in the web commit dialog"
description: "Remove a blocked value or route a verified false positive through the repository’s exception process."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Push protection", "Allow secret", "Start request"]
sources:
  - title: "GitHub Docs · Working with push protection in the GitHub UI"
    url: "https://docs.github.com/en/code-security/how-tos/secure-your-secrets/work-with-leak-prevention/push-protection-in-the-github-ui"
  - title: "GitHub Docs · Enabling push protection for your repository"
    url: "https://docs.github.com/en/code-security/how-tos/secure-your-secrets/prevent-future-leaks/enable-push-protection"
---

# Push protection in the web commit dialog

1. When **Commit changes** in the web editor triggers push protection, read the dialog’s secret type and affected location. The proposed commit is blocked.

2. For a real value return to the editor and remove every occurrence from the proposed changes. Rotate exposed credentials with the issuer.

3. For Actions configuration store sensitive values under **Settings → Secrets and variables → Actions → New repository secret**. Retry the cleaned edit.

![Real secret → Remove and rotate · False positive → Document reason · Delegated bypass → Reviewer decision](./assets/push-protection.svg)

4. For an independently confirmed harmless match, permitted users can choose **It's a false positive** or **It's used in tests** as appropriate, then **Allow secret**.

5. With delegated bypass use **Start request**, explain the match without quoting sensitive values and click **Submit request**. Reviewers decide whether to allow it.

6. A bypass can create a secret scanning alert and notify administrators. It leaves the credential’s validity unchanged.
