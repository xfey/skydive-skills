---
name: github-web-immutable-releases
title: "Immutable releases and attestations"
description: "Identify locked assets, editable metadata and the scope of a release attestation."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Immutable", "Attestation", "Release assets"]
sources:
  - title: "GitHub Docs · Preventing changes to your releases"
    url: "https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/establish-provenance-and-integrity/prevent-release-changes"
  - title: "GitHub Docs · Immutable releases"
    url: "https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases"
  - title: "GitHub Docs · Managing releases in a repository"
    url: "https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository"
---

# Immutable releases and attestations

1. In repository **Settings → General → Releases** select **Enable release immutability**. This affects future releases. Existing releases are unchanged.

2. Use **Releases → Draft a new release → Save draft**. Check the tag target and upload all assets while the release is a draft.

3. **Publish release** locks the tag to its commit. The tag cannot move or be deleted while the immutable release exists.

![Tag → SHA → Locked · Binaries → Locked · Title and notes → Editable](./assets/immutable-releases.svg)

4. On the release page look for the lock and **Immutable** below the title. Attached assets cannot be added, replaced or removed after publication.

5. GitHub automatically creates a release attestation binding the tag, commit SHA and release assets. It records what was published without assessing code quality.

6. Use the pencil and **Update release** to revise the title, notes, pre-release or Latest setting. Corrected binaries need a new release.
