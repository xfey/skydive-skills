---
name: github-web-environment-rules
title: "Deployment reviewers, timers and branch rules"
description: "Restrict which refs can deploy and set the approval and delay requirements."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Environments", "Wait timer", "Deployment branches", "Required reviewers"]
sources:
  - title: "GitHub Docs · Managing environments for deployment"
    url: "https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments"
  - title: "GitHub Docs · Deployments and environments"
    url: "https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments"
---

# Deployment reviewers, timers and branch rules

1. Open repository **Settings → Environments → New environment**, enter a unique name and click **Configure environment**. Select an existing name to edit it.

2. Enable **Required reviewers** and choose up to six users or teams with read access. One approval suffices. **Prevent self-review** excludes the initiator.

3. **Wait timer** accepts 1–43,200 minutes from the job trigger. Click **Save protection rules**. On Free, Pro and Team these two controls require a public repository.

![Branch or tag → Ref eligibility · Review + timer → Protection rules · Job starts → Secrets available](./assets/environment-rules.svg)

4. Under **Deployment branches and tags** choose **No restriction**, **Protected branches only** or **Selected branches and tags**.

5. With no branch protection rules, the protected-only mode allows all branches. For explicit patterns click **Add deployment branch or tag rule**.

6. Choose **Branch** or **Tag**, enter a pattern and click **Add rule**. `release/*` covers `release/v1` but a single star cannot cross another slash.
