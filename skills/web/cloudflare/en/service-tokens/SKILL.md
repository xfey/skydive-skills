---
name: cloudflare-service-tokens
title: "Access service tokens and credential rotation"
description: "Authorize non-browser clients with a named credential pair and Service Auth policy."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Access", "Service Auth", "Service Tokens"]
sources:
  - title: "Cloudflare Docs · Service tokens"
    url: "https://developers.cloudflare.com/cloudflare-one/access-controls/service-credentials/service-tokens/"
  - title: "Cloudflare Docs · Policies"
    url: "https://developers.cloudflare.com/cloudflare-one/access-controls/policies/"
---

# Access service tokens and credential rotation

**Zero Trust → Access controls → Service credentials → Service Tokens**

Authorize non-browser clients with a named credential pair and Service Auth policy.

- Select **Create Service Token**. Give each client a distinct name, choose **Service Token Duration** and select **Generate token**.

- Copy the **Client ID** and one-time **Client Secret**. Store the secret in the caller’s secret manager. Creating a token alone grants no application access.

- Edit the Access application. Attach a **Service Auth** policy with **Include → Service Token** and select this token by name. Save the application.

![ID + secret → Service Auth → Allowed token / ID only → Missing secret → No grant](./assets/diagram.svg)

- Configure the client’s HTTPS request headers `CF-Access-Client-Id` and `CF-Access-Client-Secret`. Send both on every request to a Service Auth-only app.

- For rotation authorize a second token, update the caller and verify access before revoking the old token. Extending duration alone leaves the existing secret valid.
