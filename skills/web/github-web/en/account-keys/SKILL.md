---
name: github-web-account-keys
title: "Account SSH and GPG public keys"
description: "Separate authentication keys from signing keys and review account registrations."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["SSH and GPG keys", "Authentication key", "Signing key"]
sources:
  - title: "GitHub Docs · Adding a new SSH key to your GitHub account"
    url: "https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account"
  - title: "GitHub Docs · Adding a GPG key to your GitHub account"
    url: "https://docs.github.com/en/authentication/managing-commit-signature-verification/adding-a-gpg-key-to-your-github-account"
  - title: "GitHub Docs · Reviewing your SSH keys"
    url: "https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/reviewing-your-ssh-keys"
---

# Account SSH and GPG public keys

1. Open personal **Settings → SSH and GPG keys**. **New SSH key** registers a public key to your account across authorized repositories.

2. Enter a descriptive **Title**. Choose **Authentication Key** for access or **Signing Key** for verifying signed commits and tags.

3. Paste the complete SSH public key into **Key** and click **Add SSH key**. Register the same public key twice to use it for both purposes.

![SSH · Authentication → Account access · SSH · Signing → Signature verification · GPG · Public key → Signature verification](./assets/account-keys.svg)

4. For OpenPGP choose **New GPG key**. Paste the complete public block, including its BEGIN and END lines, then click **Add GPG key**.

5. For GPG verification the committer email must match a key identity and a verified account email. Adding a public key cannot sign existing commits.

6. Compare fingerprints and last-use details on the settings page. **Delete** removes an obsolete registration. Repository deploy keys have a separate settings page.
