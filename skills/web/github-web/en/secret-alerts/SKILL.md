---
name: github-web-secret-alerts
title: "Secret scanning alerts and credential revocation"
description: "Trace exposed credentials and record the difference between revocation and alert closure."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Secret scanning", "Report leak", "Revoke", "Close as"]
sources:
  - title: "GitHub Docs · Viewing and filtering alerts from secret scanning"
    url: "https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-secret-scanning-alerts/viewing-alerts"
  - title: "GitHub Docs · Resolving alerts from secret scanning"
    url: "https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-secret-scanning-alerts/resolving-alerts"
  - title: "GitHub Docs · Remediate leaked secrets"
    url: "https://docs.github.com/en/code-security/tutorials/remediate-leaked-secrets"
---

# Secret scanning alerts and credential revocation

1. Open **Security and quality → Secret scanning** in the repository. Select an alert and check the secret type, validity if available and detected locations.

2. Follow the file or commit links to identify affected uses. Removing the latest occurrence leaves earlier revisions and does not invalidate a credential.

3. Revoke the exposed credential at its issuer and replace it for dependent services. For a GitHub token open personal **Settings → Developer settings → Personal access tokens**.

![Alert → Identify issuer · Revoke or rotate → Invalidate old value · Close alert → Record outcome](./assets/secret-alerts.svg)

4. For eligible GitHub tokens in private repositories, **Report leak** submits the token to GitHub for revocation. Read the confirmation for affected integrations.

5. Return to the alert and select **Close as**. Use **Revoked** only after invalidation, or the matching false-positive reason for a non-secret.

6. Add a comment describing the outcome without copying the secret and click **Close alert**. The closure records triage separately from provider actions.
