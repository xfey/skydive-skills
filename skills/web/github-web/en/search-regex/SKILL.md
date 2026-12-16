---
name: github-web-search-regex
title: "Regular expressions and Boolean code search"
description: "Group alternatives, exclude paths and match exact symbol names with anchors."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Code Search", "regex", "AND", "OR", "NOT"]
sources:
  - title: "GitHub Docs · Understanding GitHub Code Search syntax"
    url: "https://docs.github.com/en/search-github/github-code-search/understanding-github-code-search-syntax"
---

# Regular expressions and Boolean code search

1. In `/` search enter `(read OR write) AND language:go NOT path:test/`, press Enter and select **Code**.

2. Spaces between terms imply `AND`. Group alternatives with parentheses so the language and exclusion apply to both terms.

3. Use `"read buffer"` for a literal phrase or `/read\s+buffer/` for a pattern with variable whitespace. Surround a regular expression with slashes.

![(read OR write) → Either term · AND language:go → Keep Go · NOT path:test/ → Exclude tests](./assets/search-regex.svg)

4. `path:/^src\/.*\.go$/` anchors the directory and extension. Escape internal slashes as `\/` and literal dots as `\.`.

5. `symbol:/^Parse$/` matches a full symbol name. For case-sensitive text use `content:/(?-i)Parse/`.

6. Look-around assertions are unsupported. Use `NOT content:"deprecated"` to exclude whole files containing that text, even on a different line.
