---
name: cloudflare-kv-browser
title: "KV namespaces and key-value browsing"
description: "Browse stored values, edit a key and account for delayed regional visibility."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Workers KV", "Namespace", "KV Pairs"]
sources:
  - title: "Cloudflare Docs · Getting started"
    url: "https://developers.cloudflare.com/kv/get-started/"
  - title: "Cloudflare Docs · How KV works"
    url: "https://developers.cloudflare.com/kv/concepts/how-kv-works/"
---

# KV namespaces and key-value browsing

**Account → Storage & databases → Workers KV → Namespace → KV Pairs**

Browse stored values, edit a key and account for delayed regional visibility.

- Select **Create instance** and name the namespace, or open an existing namespace. Check its ID against the consuming Worker’s **Bindings** before editing.

- Open **KV Pairs** and locate the exact case-sensitive key. A prefix like `config:` groups related names by convention. Slashes remain part of the key.

- Enter **Key** and **Value**, then **Add entry**. For existing values use the row’s edit control. Keep the expected format, especially quotes and braces in JSON text.

![KV Pairs → config:lang → New value / Remote read → Cached value → Refresh after TTL](./assets/diagram.svg)

- An update replaces the full value. A dashboard read can differ from a remote Worker for 60 seconds or longer depending on cache TTL. Missing lookups are cached too.

- Check the exact namespace and key before retrying a write. Concurrent changes can overwrite one another. KV is unsuitable for counters requiring atomic increments.
