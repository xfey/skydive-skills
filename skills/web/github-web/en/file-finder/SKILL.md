---
name: github-web-file-finder
title: "Repository shortcuts and File Finder"
description: "Jump between tabs and find a path on the selected branch."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Go to file", "Keyboard shortcuts", "File Finder"]
sources:
  - title: "GitHub Docs · Keyboard shortcuts"
    url: "https://docs.github.com/en/get-started/accessibility/keyboard-shortcuts"
  - title: "GitHub Docs · Finding files on GitHub"
    url: "https://docs.github.com/en/search-github/searching-on-github/finding-files-on-github"
---

# Repository shortcuts and File Finder

1. On **Code**, select the branch or tag, then press `t` or click **Go to file**. Type fragments of the path or filename.

2. Use ↑/↓ to highlight a match and Enter to open it. In a file press `l` and enter a line number.

3. The finder skips directories such as `vendor` and `build` by default. Try `/` and a `path:vendor/` code query for indexed files.

![t → Find a file · / → Search GitHub · ? → Page shortcuts](./assets/file-finder.svg)

4. Press `g c` for **Code** or `g i` for **Issues**. Tap the keys in sequence after leaving text fields.

5. Use `g p` for **Pull requests**, `g a` for **Actions**, and `g n` for the notifications inbox.

6. Press `?` for page-specific bindings. If single letters do nothing, check **Settings → Accessibility → Keyboard shortcuts**.
