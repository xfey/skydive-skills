---
name: github-web-release-notes
title: "Generate release notes between tags"
description: "Select the comparison range and group merged changes by label."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Generate release notes", "Previous tag", "release.yml"]
sources:
  - title: "GitHub Docs · Automatically generated release notes"
    url: "https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes"
  - title: "GitHub Docs · Managing releases in a repository"
    url: "https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository"
---

# Generate release notes between tags

1. Open **Releases → Draft a new release**. Set **Choose a tag** and, for a new tag, **Target** before generating text.

2. Choose **Previous tag** explicitly to compare against the intended version, especially when maintaining several release lines.

3. Click **Generate release notes** above the description. GitHub lists merged pull requests, contributors and a full changelog link.

![Previous tag → Start boundary · Release tag → End boundary · Generated notes → PRs and contributors](./assets/release-notes.svg)

4. Follow the comparison link to check the tag range. Edit the generated Markdown to explain breaking changes or migration steps.

5. For reusable grouping use **Code → Add file → Create new file** to add `.github/release.yml`. Under `changelog.categories` pair category titles with PR labels.

6. Use `changelog.exclude` for labels or authors to omit. Commit the configuration to the default branch and generate notes in a draft to inspect the grouping.
