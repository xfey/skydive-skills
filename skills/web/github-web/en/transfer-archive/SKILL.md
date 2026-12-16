---
name: github-web-transfer-archive
title: "Transfer ownership or archive a repository"
description: "Predict which URLs redirect after transfer and which operations freeze on archive."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Danger Zone", "Transfer", "Archive", "Unarchive"]
sources:
  - title: "GitHub Docs · Transferring a repository"
    url: "https://docs.github.com/en/repositories/creating-and-managing-repositories/transferring-a-repository"
  - title: "GitHub Docs · Archiving repositories"
    url: "https://docs.github.com/en/repositories/archiving-a-github-repository/archiving-repositories"
---

# Transfer ownership or archive a repository

1. With admin access open **Settings → General → Danger Zone**. Choose **Transfer** to move the repository with its issues, pull requests and history.

2. Select one of your organizations or **Specify an organization or username**. The destination must allow creation and cannot already own the same repository name.

3. Type the requested repository name and click **I understand, transfer this repository**. A receiving personal account may need to accept by email.

![Transfer → Owner changes · Archive → Read-only repository · Unarchive → Editing resumes](./assets/transfer-archive.svg)

4. Old repository links redirect until the old path is reused. GitHub Pages URLs do not redirect with the repository.

5. To retain ownership and freeze activity, choose **Archive this repository**, enter the requested name and confirm. Code, issues, PRs and permissions become read-only.

6. The archive remains visible to existing readers. Use **Danger Zone → Unarchive this repository** and confirm to resume changes.
