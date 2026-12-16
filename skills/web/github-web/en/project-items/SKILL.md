---
name: github-web-project-items
title: "Project items and draft conversion"
description: "Add repository items in bulk or convert project-only drafts into issues."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Projects v2", "Draft issue", "Convert to issue"]
sources:
  - title: "GitHub Docs · Adding items to your project"
    url: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/managing-items-in-your-project/adding-items-to-your-project"
  - title: "GitHub Docs · Converting draft issues to issues"
    url: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/managing-items-in-your-project/converting-draft-issues-to-issues"
---

# Project items and draft conversion

1. Open **Projects → project**. In the bottom row of a table paste an issue or PR URL and press Enter to add it.

2. Type `#` to pick a repository and search by title. For bulk selection use **+ → Add item from repository → Add selected items**.

3. In a project press **⌘K** (**Ctrl+K** on Windows/Linux) and search for **Add items** to open the same picker.

![Paste URL → Link existing work · Type a title → Project draft · Convert to issue → Choose repository](./assets/project-items.svg)

4. Typing a title alone and pressing Enter creates a draft issue in this project. Open its title to add Markdown and click **Save**.

5. Drafts accept assignees and custom fields. Mentions and assignments do not notify people while the item remains a draft.

6. Open the row or card menu → **Convert to issue**, then choose the destination repository. Repository labels and milestones become available.
