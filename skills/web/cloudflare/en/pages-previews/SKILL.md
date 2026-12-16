---
name: cloudflare-pages-previews
title: "Preview branches and production rollback"
description: "Select branches for previews, protect preview URLs and restore a production deployment."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Pages", "Preview deployments", "Rollback"]
sources:
  - title: "Cloudflare Docs · Branch deployment controls"
    url: "https://developers.cloudflare.com/pages/configuration/branch-build-controls/"
  - title: "Cloudflare Docs · Preview deployments"
    url: "https://developers.cloudflare.com/pages/configuration/preview-deployments/"
  - title: "Cloudflare Docs · Rollbacks"
    url: "https://developers.cloudflare.com/pages/configuration/rollbacks/"
---

# Preview branches and production rollback

**Workers & Pages → Pages project → Settings → Build → Branch control**

Select branches for previews, protect preview URLs and restore a production deployment.

- Select the production branch and decide whether pushes trigger automatic production builds. Set preview deployments to all, none or **Custom branches**.

- Custom exclusions run before inclusions. Include `feature/*` and exclude `feature/draft*` to skip drafts. Unmatched branches are skipped.

- In **Deployments** open a preview. The hash URL identifies that build. The normalized branch alias follows the latest successful preview for the branch.

![feature/ui → Preview build → Branch alias / main → Production build → Custom domain](./assets/diagram.svg)

- Previews are public by default. Use **Settings → General → Enable access policy** to gate previews. Review production access independently.

- Under **Deployments → All deployments**, choose a successful production build → **… → Rollback to this deployment**. This switches serving versions without reverting Git. Preview builds are ineligible.
