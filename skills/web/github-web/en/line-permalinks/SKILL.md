---
name: github-web-line-permalinks
title: "Commit permalinks and line ranges"
description: "Pin a file revision and quote precise lines in an issue or review."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Copy permalink", "Reference in new issue", "Line range"]
sources:
  - title: "GitHub Docs · Creating a permanent link to a code snippet"
    url: "https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-a-permanent-link-to-a-code-snippet"
  - title: "GitHub Docs · Getting permanent links to files"
    url: "https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files"
  - title: "GitHub Docs · Creating an issue"
    url: "https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-an-issue"
---

# Commit permalinks and line ranges

1. Open **Code → file** and press `y`. The address changes from a branch path to a canonical URL containing the full commit SHA.

2. Click line number 10 for `#L10`. Hold Shift and click 25 to select lines 10 through 25, encoded as `#L10-L25`.

3. Open **… → Copy permalink** beside the selection to capture both the revision and the range in one link.

![/blob/main/ → Moving branch · /blob/7fa2bc…/ → Fixed revision · #L10-L25 → Inclusive range](./assets/line-permalinks.svg)

4. Paste it on its own line in a comment in the same repository to render a snippet. Across repositories expect a link.

5. For a new report use **… → Reference in new issue** beside the selected lines. GitHub inserts the reference into the issue body.

6. From a PR diff open **Files changed** and choose **View file** (or **View**) in the file menu. Line numbers in the full file refer to one revision, avoiding ambiguity between diff sides.
