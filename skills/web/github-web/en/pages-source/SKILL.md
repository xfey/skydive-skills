---
name: github-web-pages-source
title: "Pages publishing source and deployment history"
description: "Choose a branch folder or a custom Actions build and locate deployment failures."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Pages", "Deploy from a branch", "GitHub Actions"]
sources:
  - title: "GitHub Docs · Configuring a publishing source for your GitHub Pages site"
    url: "https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site"
  - title: "GitHub Docs · Creating a GitHub Pages site"
    url: "https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site"
---

# Pages publishing source and deployment history

1. Open repository **Settings → Pages → Build and deployment → Source**. Choose **Deploy from a branch** for static files or a standard Jekyll build.

2. Under **Branch** choose an existing branch and either `/(root)` or `/docs`. Click **Save**. The entry file belongs at the top of that folder.

3. Look for `index.html`, `index.md` or `README.md` in that source. Removing a selected `/docs` folder breaks the build.

![Branch · / (root) → Site at repository root · Branch · /docs → Site in docs folder · GitHub Actions → Workflow artifact](./assets/pages-source.svg)

4. Choose **GitHub Actions** for a custom generator. Select **Configure** on a suggested workflow, review its build and upload steps and commit it.

5. The workflow must deploy a Pages artifact with the entry file at its root. Switching the source alone does not publish a build.

6. Open **Actions** and inspect the Pages run’s build and deployment jobs, even for branch publishing. **Settings → Pages → Visit site** opens the published URL.
