---
name: cloudflare-rocket-loader
title: "Rocket Loader timing and script exclusions"
description: "Defer JavaScript and isolate dependencies that require the original timing."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Rocket Loader", "Auto Minify", "JavaScript"]
sources:
  - title: "Cloudflare Docs · Enable"
    url: "https://developers.cloudflare.com/speed/optimization/content/rocket-loader/enable/"
  - title: "Cloudflare Docs · Turn off Auto Minify via API"
    url: "https://developers.cloudflare.com/speed/optimization/content/troubleshooting/disable-auto-minify/"
---

# Rocket Loader timing and script exclusions

**Zone → Speed → Settings → Content Optimization → Rocket Loader**

Defer JavaScript and isolate dependencies that require the original timing.

- Rocket Loader defers inline and external JavaScript until after rendering while preserving intended script order. Compare first paint and interaction readiness separately.

- Compare Console errors and the Network waterfall with the feature on and off. Test forms, early event handlers and scripts dependent on globals.

- For one external dependency, place `data-cfasync="false"` before `src` in its original script tag. Exclude prerequisite scripts as well. Dynamically setting the attribute is too late.

![Normal script → Page render → Deferred execution / data-cfasync=false → Excluded script → Original timing](./assets/diagram.svg)

- For a whole path choose **Rules → Overview → Create rule → Configuration Rule**, match the document path and turn **Rocket Loader** off there.

- **Auto Minify** is deprecated. Use build-time minification for HTML, CSS and JS. Script deferral changes execution time independently of file size.
