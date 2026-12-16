---
name: github-web-review-states
title: "Submit reviews and dismiss stale decisions"
description: "Separate pending feedback, approval requirements and dismissal history."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Approve", "Request changes", "Dismiss review"]
sources:
  - title: "GitHub Docs · Reviewing proposed changes in a pull request"
    url: "https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request"
  - title: "GitHub Docs · Pull request reviews"
    url: "https://docs.github.com/en/pull-requests/reference/pull-request-reviews"
  - title: "GitHub Docs · Dismissing a pull request review"
    url: "https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/dismissing-a-pull-request-review"
---

# Submit reviews and dismiss stale decisions

1. In **Files changed**, use **Start a review** then **Add review comment**. Pending comments stay private until submission.

2. Click **Review changes** and enter a summary. **Comment** publishes feedback without granting approval or requesting changes.

3. Choose **Approve** to endorse the diff. Authors cannot approve their own PRs. The target branch determines which approvals count.

![Comment → Feedback without a vote · Approve → Positive review · Request changes → May block merging](./assets/review-states.svg)

4. **Request changes** asks for revisions and can block merging under required reviews. Click **Submit review** to publish the decision and comments together.

5. With **Dismiss stale pull request approvals when new commits are pushed**, a changed diff can invalidate prior approvals. Request a fresh review.

6. If authorized, expand the review summary in **Conversation → … → Dismiss review**. Enter a reason and confirm. The review remains as a comment.
