---
name: github-web-web-editor
title: "Branch edits in github.dev"
description: "Stage selected browser edits and publish them together to a branch."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["github.dev", "Source Control", "Commit & Push"]
sources:
  - title: "GitHub Docs · Using VS Code for the Web from GitHub"
    url: "https://docs.github.com/en/codespaces/the-githubdev-web-based-editor"
  - title: "GitHub Docs · Keyboard shortcuts"
    url: "https://docs.github.com/en/get-started/accessibility/keyboard-shortcuts"
---

# Branch edits in github.dev

1. Signed in on a repository or pull request, press `.` to open **github.dev** in place or `>` to keep GitHub open in another tab.

2. From a file, the menu beside the pencil also offers **github.dev**. This browser editor has no compute environment for builds.

3. Click the branch name in the status bar. Select a branch or type a name and choose **Create new branch**.

![Changes → Browser storage · Staged Changes → Selected files · Commit & Push → Remote branch](./assets/web-editor.svg)

4. Open files from **Explorer**. Unsynced edits live in browser storage and may disappear if site data is cleared.

5. In **Source Control → Changes**, inspect each diff. Click **+** beside a file to stage it or beside **Changes** to stage all.

6. Enter a message and click **Commit & Push**. If you lack write access, follow the fork prompt and use the pull request icon to propose changes.
