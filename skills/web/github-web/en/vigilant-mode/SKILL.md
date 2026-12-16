---
name: github-web-vigilant-mode
title: "Vigilant mode and signature badges"
description: "Interpret verification status when authors and committers differ."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Vigilant mode", "Verified", "Partially verified", "Unverified"]
sources:
  - title: "GitHub Docs · About commit signature verification"
    url: "https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification"
  - title: "GitHub Docs · Displaying verification statuses for all of your commits"
    url: "https://docs.github.com/en/authentication/managing-commit-signature-verification/displaying-verification-statuses-for-all-of-your-commits"
  - title: "GitHub Docs · Checking your commit and tag signature verification status"
    url: "https://docs.github.com/en/authentication/troubleshooting-commit-signature-verification/checking-your-commit-and-tag-signature-verification-status"
---

# Vigilant mode and signature badges

1. Open a pull request’s **Commits** tab or repository **Releases → Tags**. Click the verification badge beside a commit or tag to inspect its signature.

2. **Verified** indicates GitHub verified the signature. GitHub signs web interface commits automatically. The badge gives no review or test result.

3. Without vigilant mode, unsigned commits typically have no badge. An invalid or unverifiable signature can display **Unverified**.

![Verified → Valid signature · Partially verified → Distinct vigilant author · Unverified → Failed or missing signature](./assets/vigilant-mode.svg)

4. In personal **Settings → SSH and GPG keys → Vigilant mode** select **Flag unsigned commits as unverified**.

5. Unsigned commits attributed to you as author or committer can now display **Unverified**. The setting changes visibility without enforcing branch rules.

6. **Partially verified** means the committer’s signature verified but a different author has vigilant mode enabled. That signature cannot establish the other author’s consent.
