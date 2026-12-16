---
name: github-web-blame-history
title: "Blame and file history"
description: "Find the last edit to a line and step past unrelated changes."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Blame", "History", "Commits"]
sources:
  - title: "GitHub Docs · Viewing and understanding files"
    url: "https://docs.github.com/en/repositories/working-with-files/using-files/viewing-and-understanding-files"
  - title: "GitHub Docs · Commits"
    url: "https://docs.github.com/en/pull-requests/reference/commits"
  - title: "GitHub Docs · Comparing commits"
    url: "https://docs.github.com/en/pull-requests/how-tos/commit-changes/comparing-commits"
---

# Blame and file history

1. Choose the branch on **Code**. **Commits** above the tree opens branch history. Open a file and click **History** to narrow the list to that path.

2. Open a commit message or short SHA to inspect its patch. Check the parent link for the preceding snapshot.

3. In the file click **Blame**. Each block shows the author, date and commit that last changed those lines.

![Blame → Latest edit · Prior blame → Earlier attribution · Commit → Full patch](./assets/blame-history.svg)

4. If a formatting pass masks the original edit, click the stacked rectangles labeled **View blame prior to this change** beside that commit.

5. Find the same text in the older snapshot and repeat. Line numbers can shift and the last editor may differ from the original author.

6. If **Ignoring revisions in .git-blame-ignore-revs** appears, append `~` to the SHA in the blame URL to include skipped edits. **Code** exits blame.
