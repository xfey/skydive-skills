---
name: github-web-suggestions
title: "Multi-line suggestions and batch commits"
description: "Replace an exact line range and apply compatible suggestions in one commit."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Suggestion", "Add suggestion to batch", "Commit suggestions"]
sources:
  - title: "GitHub Docs · Commenting on a pull request"
    url: "https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/commenting-on-a-pull-request"
  - title: "GitHub Docs · Incorporating feedback in your pull request"
    url: "https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/incorporating-feedback-in-your-pull-request"
---

# Multi-line suggestions and batch commits

1. In **Files changed**, drag from the first line number through the last or select the first and Shift-click the last. Click the blue comment icon on the last line.

2. Click **Suggestion**. Inside the fenced `suggestion` block leave the complete replacement, including indentation and any selected lines that should survive.

3. Write the explanation outside the fence. **Comment** publishes immediately. **Start a review** holds it until **Submit review**.

![The suggestion block replaces the entire selection on lines 8–10.](./assets/suggestions.svg)

4. With permission to update the head branch, use **Commit suggestion** for one replacement or **Add suggestion to batch** on each compatible suggestion.

5. Click **Commit suggestions**, edit the message and choose **Commit changes**. The batch creates one commit on the PR’s source branch.

6. Overlapping suggestions or edits to the underlying lines can prevent application. Reopen the current diff and select the updated range.
