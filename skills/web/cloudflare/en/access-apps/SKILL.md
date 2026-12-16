---
name: cloudflare-access-apps
title: "Self-hosted Access applications and sign-in"
description: "Protect an exact public hostname with identity checks and a defined session lifetime."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Cloudflare Access", "Self-hosted", "OTP"]
sources:
  - title: "Cloudflare Docs · Publish a self-hosted application to the Internet"
    url: "https://developers.cloudflare.com/cloudflare-one/access-controls/applications/http-apps/self-hosted-public-app/"
  - title: "Cloudflare Docs · One-time PIN login"
    url: "https://developers.cloudflare.com/cloudflare-one/integrations/identity-providers/one-time-pin/"
---

# Self-hosted Access applications and sign-in

**Zero Trust → Access controls → Applications → Create new application**

Protect an exact public hostname with identity checks and a defined session lifetime.

- Choose **Self-hosted and private → Add public hostname**. Select the active domain, subdomain and optional protected path. Match the hostname users actually open.

- Under **Access policies** attach or create an **Allow** policy with named email addresses or an authorized group. Without a matching grant Access denies entry.

- For email OTP, add **Zero Trust → Integrations → Identity providers → Add new identity provider → One-time PIN**. The PIN expires ten minutes after request.

![Approved email → OTP · 10 min → Access session / IdP group → Group claim → Policy decision](./assets/diagram.svg)

- In **Login methods**, restrict providers as needed. A group claim from a corporate IdP requires a login that supplies that claim. Email OTP alone cannot provide it.

- Set **Session Duration**, create the app and test the protected URL in a private window. Use a tunnel or validate Access tokens at the origin so direct access cannot bypass the check.
