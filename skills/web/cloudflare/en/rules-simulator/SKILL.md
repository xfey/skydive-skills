---
name: cloudflare-rules-simulator
title: "Rules simulator and request evaluation"
description: "Reproduce a request’s matching conditions and read the ordered evaluation steps."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Rules simulator", "Trace", "Request headers"]
sources:
  - title: "Cloudflare Docs · Use Rules simulator"
    url: "https://developers.cloudflare.com/rules/simulator/how-to/"
  - title: "Cloudflare Docs · Phases list"
    url: "https://developers.cloudflare.com/ruleset-engine/reference/phases-list/"
---

# Rules simulator and request evaluation

**Account → Rules → Simulator**

Reproduce a request’s matching conditions and read the ordered evaluation steps.

- In **Rules simulator** (formerly Trace) enter a full URL on a hostname in this account. Retain the exact scheme, path and query, including trailing slashes.

- Select the HTTP method. For POST, PUT or PATCH supply a representative **Request Body**. Use synthetic values for sensitive fields.

- Set **User Agent and Request Headers**, **Cookies** or **Geolocation** when they affect the filter. Change one property between simulations to isolate a condition.

![Request URL → Method + headers → Run simulation → Phase order → All configurations → Match or miss](./assets/diagram.svg)

- Choose **Run simulation**. Follow the displayed order and identify a terminating redirect, block or challenge. For a redirect simulate its destination as another request.

- Under **Results shown** select **All configurations** to expose evaluated misses. Inactive rules are excluded. Copy the configuration JSON to repeat the same input after edits.
