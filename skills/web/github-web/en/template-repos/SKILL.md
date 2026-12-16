---
name: github-web-template-repos
title: "Template repositories and independent history"
description: "Generate a fresh repository from a file structure and choose which branches to copy."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Template repository", "Use this template", "Include all branches"]
sources:
  - title: "GitHub Docs · Creating a template repository"
    url: "https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-template-repository"
  - title: "GitHub Docs · Creating a repository from a template"
    url: "https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template"
---

# Template repositories and independent history

1. With admin access open **Settings → General** on the source and select **Template repository**. Repositories containing Git LFS files cannot be templates.

2. On the template’s **Code** tab click **Use this template → Create a new repository**.

3. Choose the owner, repository name and visibility. The default choice copies files and directories from the default branch.

![Default → One starting tree · Include all branches → Unrelated histories · Fork → Shared ancestry](./assets/template-repos.svg)

4. Select **Include all branches** to copy the other branch trees as well. Generated branches have unrelated histories and cannot be merged through ordinary PRs between them.

5. Click **Create repository from template**. The new repository starts with a fresh commit and its own history.

6. Later edits to the template do not propagate. Use **Fork** when shared ancestry and upstream pull requests are needed.
