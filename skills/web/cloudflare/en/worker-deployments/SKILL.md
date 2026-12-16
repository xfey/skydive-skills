---
name: cloudflare-worker-deployments
title: "Worker deployments and version rollback"
description: "Distinguish saved Worker versions, deployed traffic and persistent data."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Workers", "Deployments", "Versions"]
sources:
  - title: "Cloudflare Docs · Dashboard"
    url: "https://developers.cloudflare.com/workers/get-started/dashboard/"
  - title: "Cloudflare Docs · Rollbacks"
    url: "https://developers.cloudflare.com/workers/versions-and-deployments/rollbacks/"
---

# Worker deployments and version rollback

**Account → Workers & Pages → Create application**

Distinguish saved Worker versions, deployed traffic and persistent data.

- Choose a starter such as **Start with Hello World!** or connect the repository for a Worker build. Set a unique Worker name and deploy.

- Open the Worker’s **Overview** and visit the assigned `workers.dev` URL if enabled. **Edit code** opens the browser editor for supported Workers. Preview a request before deploying.

- A version captures code and versioned configuration. **Deployments** shows which versions actually receive traffic. Check the percentage if a gradual rollout is active.

![Version A → 90% → Split traffic / Rollback to A → 100% → Same storage](./assets/diagram.svg)

- To restore a known version open **Deployments → … → Rollback** on its row. A rollback replaces a split deployment with 100% traffic on the selected version.

- KV entries, R2 objects and D1 rows retain their current state. Check binding availability and schema compatibility. A later Git build can replace the rollback.
