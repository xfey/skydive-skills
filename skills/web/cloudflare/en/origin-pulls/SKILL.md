---
name: cloudflare-origin-pulls
title: "Authenticated Origin Pulls and server trust"
description: "Require Cloudflare to present a client certificate on the origin connection."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Authenticated Origin Pulls", "AOP", "mTLS"]
sources:
  - title: "Cloudflare Docs · Global"
    url: "https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull/set-up/global/"
  - title: "Cloudflare Docs · Cloudflare origin CA"
    url: "https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/"
---

# Authenticated Origin Pulls and server trust

**Zone → SSL/TLS → Origin Server → Authenticated Origin Pulls**

Require Cloudflare to present a client certificate on the origin connection.

- Use **Full** or stronger, preferably **Full (strict)**. Strict validates the server to Cloudflare. Authenticated Origin Pulls (AOP) validates the client to the origin.

- For **Global**, download the Cloudflare AOP CA from the setup guide. Load it as the origin’s trusted client CA. Keep the server certificate and key in place.

- First request client certificates without requiring them. Turn **Global** on and check origin TLS logs for successful client verification on each affected host.

![Origin → Server cert → Edge validates / Cloudflare → AOP client cert → Origin validates](./assets/diagram.svg)

- Then require verified client certificates at the origin. Direct clients without credentials will fail. To roll back, relax the origin requirement before disabling AOP.

- Global credentials are shared across Cloudflare. For zone or hostname identity, evaluate a dedicated client certificate and the corresponding trust scope.
