---
name: github-web-code-search
title: "Code search scopes and symbol queries"
description: "Combine repository, path and language qualifiers to isolate definitions or content."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Code Search", "repo:", "path:", "symbol:", "language:"]
sources:
  - title: "GitHub Docs · Understanding GitHub Code Search syntax"
    url: "https://docs.github.com/en/search-github/github-code-search/understanding-github-code-search-syntax"
  - title: "GitHub Docs · Navigating code on GitHub"
    url: "https://docs.github.com/en/repositories/working-with-files/using-files/navigating-code-on-github"
---

# Code search scopes and symbol queries

1. Press `/`, enter `repo:OWNER/REPO language:python symbol:parse`, press Enter and choose **Code**. Replace the owner and repository together.

2. Use `org:ORG` instead of a single repository to search accessible repositories owned by that organization.

3. A bare term matches file content or path. `content:"class Parser"` requires that literal phrase in the file body.

![repo:OWNER/REPO → Repository · path:/src/**/*.py → Python paths · symbol:parse → Definitions](./assets/code-search.svg)

4. `path:src/` matches a path fragment. In a glob, a leading slash anchors the pattern at the root and `**` can span directories.

5. `language:go symbol:WithContext` returns parsed definitions in supported languages. Remove `symbol:` to find textual uses as well.

6. Open a result and use the symbols pane for references. Code search indexes the default branch and can omit large or unindexed files.
