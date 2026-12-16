---
name: cloudflare-worker-secrets
title: "Worker environment variables and secrets"
description: "Choose visible runtime configuration or a write-only secret and rotate it across versions."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Workers", "Environment variables", "Secrets"]
sources:
  - title: "Cloudflare Docs · Environment variables"
    url: "https://developers.cloudflare.com/workers/configuration/environment-variables/"
  - title: "Cloudflare Docs · Secrets"
    url: "https://developers.cloudflare.com/workers/configuration/secrets/"
---

# Worker environment variables and secrets

**Workers & Pages → Worker → Settings → Variables and Secrets → Add**

Choose visible runtime configuration or a write-only secret and rotate it across versions.

- Select the Worker serving the intended environment. Runtime variables are separate from Git build variables. Match **Variable name** exactly to the application binding.

- Use **Text** for visible strings and **JSON** for structured configuration where available. A text value of `false` remains a string.

- Select **Secret** for a credential. Paste the value and choose **Deploy**. The name remains visible but the dashboard cannot reveal the saved value.

![Text → Deploy → Visible value / Secret → Deploy → Name only in UI](./assets/diagram.svg)

- For rotation provision the replacement first, update the secret and deploy. Verify the receiving service accepts it before revoking the previous credential.

- When changing binding type, stage a new name and update references before removing the old binding. Never echo secret values in preview output or live logs.
