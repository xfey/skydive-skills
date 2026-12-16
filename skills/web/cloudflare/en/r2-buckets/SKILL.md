---
name: cloudflare-r2-buckets
title: "R2 bucket objects and public domains"
description: "Upload an object and control public access through a custom domain or development URL."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["R2", "Buckets", "r2.dev"]
sources:
  - title: "Cloudflare Docs · Create new buckets"
    url: "https://developers.cloudflare.com/r2/buckets/create-buckets/"
  - title: "Cloudflare Docs · Upload objects"
    url: "https://developers.cloudflare.com/r2/objects/upload-objects/"
  - title: "Cloudflare Docs · Public buckets"
    url: "https://developers.cloudflare.com/r2/buckets/public-buckets/"
---

# R2 bucket objects and public domains

**Account → Storage & databases → R2 object storage → Overview**

Upload an object and control public access through a custom domain or development URL.

- Select **Create bucket**, use 3–63 lowercase letters, digits or hyphens with no leading or trailing hyphen and review location and storage class before creation. A new bucket starts private.

- Open the bucket → **Upload**, select a file and confirm. Inspect the exact object key including prefixes and case. A repeated key can replace existing content.

- For production open **Settings → Custom Domains → Add**. Enter a hostname in an active same-account zone, review the DNS entry and **Connect Domain**.

![Custom domain → WAF + cache → R2 object / r2.dev → Public development → Same object](./assets/diagram.svg)

- Once active, test the exact object path, e.g. `/images/logo.svg`. The bucket root does not list objects. Use the custom domain for WAF, Access and cache controls.

- **Public Development URL → Enable** opens a separate rate-limited `r2.dev` endpoint after typing `allow`. For protected delivery select **Disable** and type `disallow` to close this independent public path.
