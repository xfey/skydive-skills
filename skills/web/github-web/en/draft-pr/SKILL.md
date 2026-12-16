---
name: github-web-draft-pr
title: "Draft pull requests and review readiness"
description: "Control when reviewers are notified and when merging becomes possible."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Draft", "Ready for review", "Reviewers"]
sources:
  - title: "GitHub Docs · Creating a pull request"
    url: "https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request"
  - title: "GitHub Docs · Changing the stage of a pull request"
    url: "https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/changing-the-stage-of-a-pull-request"
---

# Draft pull requests and review readiness

1. Open **Pull requests → New pull request**. Set **base** to the receiving branch and **compare** to the branch with changes.

2. Inspect the diff, click **Create pull request** and enter the title and description.

3. Open the arrow beside the final **Create pull request** button and choose **Create draft pull request**. Availability depends on plan and visibility.

![Draft → Work in progress · Ready for review → Request code owner reviews · Convert to draft → Pause merging](./assets/draft-pr.svg)

4. A draft remains visible to repository readers and accepts comments. It cannot merge and skips automatic code owner review requests.

5. In the merge box click **Ready for review** to request matching code owners. Use **Reviewers** to request additional people or teams.

6. The author or someone with write access can choose **Reviewers → Convert to draft** and confirm. Existing discussion stays with the PR.
