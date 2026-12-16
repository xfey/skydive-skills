---
name: github-web-artifacts-caches
title: "Download artifacts and manage caches"
description: "Retrieve run outputs and isolate cache entries by branch and key."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Artifacts", "Caches", "Filter caches"]
sources:
  - title: "GitHub Docs · Downloading workflow artifacts"
    url: "https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts"
  - title: "GitHub Docs · Managing caches"
    url: "https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manage-caches"
---

# Download artifacts and manage caches

1. Signed in with read access, open **Actions → workflow → run → Summary** and scroll to **Artifacts**.

2. Click the artifact name to download it. Confirm the run’s commit and matrix variant when several builds use similar names.

3. Only uploaded, retained outputs appear. The default artifact retention is 90 days and repository or workflow settings can shorten it.

![Artifacts → Files from one run · Caches → Reusable dependencies · Key + branch → Cache lookup](./assets/artifacts-caches.svg)

4. For dependency reuse open **Actions → Management → Caches** in the sidebar. Cache entries are separate from run downloads.

5. Choose **Branch** and enter `key: key-name` in **Filter caches**. Compare size and last use across matching entries.

6. With write access click the trash icon on a specific entry to remove it. A later cache miss can trigger a fresh dependency build.
