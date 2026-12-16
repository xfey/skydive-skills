---
name: macos-shortcuts-url-encoding
title: "URL Encode, Expand URL and Open URLs"
description: "Escape individual query values, resolve redirects and choose the receiving app."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["URL Encode", "Expand URL", "Open URLs"]
sources:
  - title: "Run a shortcut from a URL · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/run-a-shortcut-from-a-url-apd624386f42/7.0/mac/26"
  - title: "Use another app’s URL scheme · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-another-apps-url-scheme-apd68802640c/7.0/mac/26"
  - title: "Request your first API · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/request-your-first-api-apd58d46713f/7.0/mac/26"
---

# URL Encode, Expand URL and Open URLs

Escape individual query values, resolve redirects and choose the receiving app.

1. Search for **URL Encode** and choose the encode operation. Feed it the value alone so `A&B` becomes `A%26B`.

2. Insert the encoded result into **URL** after the parameter name. Keep `?`, `=` and `&` between parameters as literal delimiters.

3. Switch the action to decode when reading a percent-encoded component. Applying encoding twice turns `%26` into `%2526`.

![Text — A&B → URL Encode — A%26B → URL — ?q=A%26B](./assets/diagram.svg)

4. For a shortened web link add **Expand URL**. It contacts the destination to resolve redirects and returns the resulting URL.

5. Send that token to **Open URLs** to hand it to the registered app. Choose **Get Contents of URL** when later actions need the response body.
