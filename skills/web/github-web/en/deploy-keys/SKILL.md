---
name: github-web-deploy-keys
title: "Repository deploy keys and write access"
description: "Review single-repository SSH credentials independently of personal accounts."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Deploy keys", "Allow write access", "SSH"]
sources:
  - title: "GitHub Docs · Managing deploy keys"
    url: "https://docs.github.com/en/authentication/connecting-to-github-with-ssh/managing-deploy-keys"
  - title: "GitHub Docs · Reviewing your deploy keys"
    url: "https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/reviewing-your-deploy-keys"
---

# Repository deploy keys and write access

1. With repository admin access open **Settings → Deploy keys → Add deploy key**. Organization policy can restrict this option.

2. Enter a **Title** identifying the deployment host. Paste only its SSH public key in **Key**. The private key stays with the deployment system.

3. Leave **Allow write access** clear for read-only deployments. Enabling it allows the deployment identity to push changes.

![Public key → Repository settings · Private key → Deployment host · Write access → Optional grant](./assets/deploy-keys.svg)

4. Click **Add key**. A deploy key attaches to one repository, independently of the user who added it.

5. Use separate key pairs for separate repositories. Removing the installer’s collaborator access does not revoke the key and there is no automatic expiration.

6. Review the list under **Deploy keys**. Use **Delete** on an obsolete entry to revoke it. Write permission changes require replacing the entry.
