---
name: cloudflare-pages-git
title: "Pages Git integration and build output"
description: "Connect a repository and align the build root, command and publish directory."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Pages", "Git", "Build settings"]
sources:
  - title: "Cloudflare Docs · Git integration"
    url: "https://developers.cloudflare.com/pages/get-started/git-integration/"
  - title: "Cloudflare Docs · Build configuration"
    url: "https://developers.cloudflare.com/pages/configuration/build-configuration/"
---

# Pages Git integration and build output

**Account → Workers & Pages → Create application → Continue to Pages**

Connect a repository and align the build root, command and publish directory.

- Choose **Import an existing Git repository** in the Pages flow. Authorize GitHub or GitLab for the intended repository, select it and start setup.

- Set the project name for `<project>.pages.dev` and the **Production branch**. Other branches use preview settings. Git-connected projects cannot switch directly to Direct Upload.

- Choose a framework preset and check **Root directory**. In a monorepo use the app directory containing the package manifest, e.g. `apps/web`.

![Git repository → apps/web → npm run build → dist/ → index.html → pages.dev](./assets/diagram.svg)

- Match **Build command** such as `npm run build` to **Build output directory** such as `dist` relative to that root. A prebuilt site can omit the build command.

- Choose **Save and Deploy** and open the build log under **Deployments**. A successful build with a root 404 often means the published directory lacks `index.html`.
