---
name: cloudflare-worker-bindings
title: "KV, R2, D1 and service bindings"
description: "Map runtime names to specific storage resources or another Worker."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Workers", "Bindings", "KV", "R2", "D1"]
sources:
  - title: "Cloudflare Docs · Getting started"
    url: "https://developers.cloudflare.com/kv/get-started/"
  - title: "Cloudflare Docs · Getting started"
    url: "https://developers.cloudflare.com/d1/get-started/"
  - title: "Cloudflare Docs · Service bindings"
    url: "https://developers.cloudflare.com/workers/runtime-apis/bindings/service-bindings/"
---

# KV, R2, D1 and service bindings

**Workers & Pages → Worker → Bindings → Add binding**

Map runtime names to specific storage resources or another Worker.

- Open the consuming Worker. Choose a binding type, then **Add binding**. **Variable name** is the identifier used by this Worker and may differ from the resource’s display name.

- For **KV namespace** select the intended key space, e.g. `CONFIG`. For **R2 bucket** select the object store for a name such as `FILES`. No public bucket URL is required.

- For **D1 database**, match the database and environment to the expected schema. A production and test database can both use `DB` in separate Workers.

![CONFIG → KV namespace · FILES → R2 bucket · DB → D1 database](./assets/diagram.svg)

- For **Service binding**, select the destination Worker and the appropriate entrypoint where offered. This connects Workers internally without publishing another route.

- Save the binding and deploy as prompted. Confirm name, type and destination in **Bindings**. Rebinding changes access to a resource and does not copy data.
