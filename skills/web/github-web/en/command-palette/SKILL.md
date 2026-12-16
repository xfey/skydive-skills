---
name: github-web-command-palette
title: "Command Palette scope and commands"
description: "Switch repository context, find resources and run page commands from the keyboard."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Command Palette", "Feature preview", "Ctrl+K"]
sources:
  - title: "GitHub Docs · GitHub Command Palette"
    url: "https://docs.github.com/en/get-started/accessibility/github-command-palette"
  - title: "GitHub Docs · Keyboard shortcuts"
    url: "https://docs.github.com/en/get-started/accessibility/keyboard-shortcuts"
---

# Command Palette scope and commands

1. Under your avatar open **Feature preview** and enable **GitHub Command Palette** if available. The preview defaults to off.

2. Press **⌘K** (**Ctrl+K** on Windows/Linux). In Markdown use **⌘⌥K** (**Ctrl+Alt+K**) because the shorter binding inserts a link.

3. Read the path at top left. Highlight a repository and press Tab to narrow the scope. Remove a scope segment with Backspace or Delete.

![/ → Repository files · ! → Projects · > → Run command](./assets/command-palette.svg)

4. Within the palette prefix a file with `/` or a project with `!`. Use `@` to look for accounts and repositories.

5. Type `>` to list commands. Issue and pull request commands act on the open page even if you edit the scope.

6. Choose a destination with ↑/↓ and Enter. **⌘Enter** (**Ctrl+Enter**) opens a new tab. Projects has its own palette.
