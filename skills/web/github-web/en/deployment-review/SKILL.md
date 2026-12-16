---
name: github-web-deployment-review
title: "Review pending environment deployments"
description: "Approve specific environments in a run or reject a pending job."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Review deployments", "Approve and deploy", "Reject"]
sources:
  - title: "GitHub Docs · Reviewing deployments"
    url: "https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/review-deployments"
  - title: "GitHub Docs · Managing environments for deployment"
    url: "https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments"
---

# Review pending environment deployments

1. Open **Actions → workflow → run** and locate the waiting job. The review request banner links to **Review deployments**.

2. Check the commit and branch in the run summary. Select the environments covered by this decision and optionally add a comment.

3. **Approve and deploy** satisfies the reviewer requirement. Other protection rules, including any wait timer, must also pass.

![Waiting → Select environment · Approve and deploy → Other rules pass · Running → Access granted](./assets/deployment-review.svg)

4. Environment secrets become available only after the job clears its protection rules. **Reject** fails the workflow.

5. If **Prevent self-review** is set, the person who triggered the run cannot approve it even when listed as a reviewer.

6. **Start all waiting jobs** is a separate administrator bypass for pending deployments. It is unavailable where the environment forbids bypass.
