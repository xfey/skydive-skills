---
name: github-web-fine-grained-tokens
title: "Fine-grained personal access tokens and classic scopes"
description: "Constrain a token to one owner, selected repositories and specific permissions."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Fine-grained tokens", "Tokens (classic)", "Expiration", "Repository access"]
sources:
  - title: "GitHub Docs · Managing your personal access tokens"
    url: "https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens"
  - title: "GitHub Docs · Token expiration and revocation"
    url: "https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation"
---

# Fine-grained personal access tokens and classic scopes

1. Open avatar → **Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token**.

2. Set **Token name** and **Expiration**. Organization policy may cap lifetime. Choose the user or organization under **Resource owner**.

3. Under **Repository access** choose **Only select repositories** and pick the repositories. **All repositories** also covers future repositories of that owner.

![Resource owner → One account · Repository access → Selected repositories · Permissions → Allowed operations](./assets/fine-grained-tokens.svg)

4. Use **Permissions** to grant only the operations required, such as read-only **Contents**. A token cannot grant permissions its creator lacks.

5. Click **Generate token** and store the value when shown. A pending organization approval limits access to public resources until approved.

6. **Tokens (classic)** uses broader scopes such as `repo` and lacks the repository picker. Use it only for unsupported cases where policy allows. **Delete** revokes either type.
