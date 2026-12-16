---
name: github-web-actions-secrets
title: "Repository and environment secrets and variables"
description: "Keep sensitive values in secrets and restrict deployment credentials to one environment."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Actions", "Secrets", "Variables", "Environments"]
sources:
  - title: "GitHub Docs · Using secrets in GitHub Actions"
    url: "https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets"
  - title: "GitHub Docs · Store information in variables"
    url: "https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-variables"
  - title: "GitHub Docs · Managing environments for deployment"
    url: "https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments"
---

# Repository and environment secrets and variables

1. Open repository **Settings → Secrets and variables → Actions**. Use **Secrets → New repository secret** for a sensitive value.

2. Enter **Name** and **Secret**, then **Add secret**. The value cannot be read back in Settings. Update it to replace it.

3. For readable configuration choose **Variables → New repository variable**, enter the name and value and click **Add variable**.

![Repository secret → Repository workflows · Environment secret → After protection rules pass · Variable → Visible configuration](./assets/actions-secrets.svg)

4. For a deployment open **Settings → Environments → environment** and use **Add environment secret** or **Add environment variable**.

5. Only jobs referencing that environment can use its secrets after protection rules pass. An environment secret takes precedence over a same-named repository secret.

6. Workflows read secrets through `secrets` and variables through `vars`. Ordinary fork PR runs do not receive repository secrets from the base repository.
