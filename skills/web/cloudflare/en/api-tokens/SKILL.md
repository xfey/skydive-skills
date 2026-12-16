---
name: cloudflare-api-tokens
title: "Scoped user and account API tokens"
description: "Constrain a token by permission, resource, source IP and expiry."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["API Tokens", "Global API Key", "Scopes"]
sources:
  - title: "Cloudflare Docs · Create API token"
    url: "https://developers.cloudflare.com/fundamentals/api/get-started/create-token/"
  - title: "Cloudflare Docs · Account API tokens"
    url: "https://developers.cloudflare.com/fundamentals/api/get-started/account-owned-tokens/"
---

# Scoped user and account API tokens

**My Profile → API Tokens → Create token**

Constrain a token by permission, resource, source IP and expiry.

- User tokens inherit the creator’s access limits. For account-owned automation open **Manage account → Account API tokens** or **Settings → Account settings → Account API tokens**. Check product support.

- Choose a template or **Start from scratch**. Use a Zone policy for DNS and an Account policy for account resources such as Workers. Avoid the **Global API Key**, which carries broad user authority.

- For DNS inventory choose **Zone → DNS → Read** and include the specific zone. Use **Edit** only for changes. Check every policy in a template for additional grants.

![Zone policy → DNS Read → example.com → Egress IP → Expiration → Scoped token](./assets/diagram.svg)

- Under **Client IP address filtering** allow the caller’s stable egress IP or CIDR. Set **Token expiration** (TTL) to a preset or custom date. Dynamic egress can break an allowlist.

- Select **Continue to summary**, review scope and create. The value appears only once. Copy it to protected storage. Verify replacement credentials before revoking old tokens.
