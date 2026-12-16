---
name: github-web-release-drafts
title: "Release drafts, binaries and Latest"
description: "Bind a release to a tag and choose how it appears to downloaders."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Releases", "Pre-release", "Latest", "Assets"]
sources:
  - title: "GitHub Docs · Managing releases in a repository"
    url: "https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository"
  - title: "GitHub Docs · About releases"
    url: "https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases"
---

# Release drafts, binaries and Latest

1. From the repository’s right sidebar choose **Releases → Draft a new release → Choose a tag**.

2. Select an existing tag or type a version and click **Create new tag**. For a new tag use **Target** to select the branch containing the intended commit.

3. Enter **Release title** and release notes. Drag binaries into the attachment box and wait for each upload. GitHub separately provides source archives.

![Save draft → Unpublished · Pre-release → Published preview · Latest → Featured stable version](./assets/release-drafts.svg)

4. **Save draft** keeps the release unpublished for further edits. **This is a pre-release** publishes a preview when you click **Publish release**.

5. For a stable version choose **Set as latest release** to assign the Latest label explicitly. Drafts and pre-releases cannot be Latest.

6. Choose **Publish release** when attachments are complete. On immutable releases, publication locks the tag and assets even though the notes remain editable.
