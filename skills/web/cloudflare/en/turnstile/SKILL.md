---
name: cloudflare-turnstile
title: "Turnstile widget modes, hostnames and keys"
description: "Bind a widget to permitted domains and separate public rendering from server validation."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Turnstile", "Sitekey", "Siteverify"]
sources:
  - title: "Cloudflare Docs · Create and manage widgets using the Cloudflare dashboard"
    url: "https://developers.cloudflare.com/turnstile/get-started/widget-management/dashboard/"
  - title: "Cloudflare Docs · Hostname management"
    url: "https://developers.cloudflare.com/turnstile/additional-configuration/hostname-management/"
  - title: "Cloudflare Docs · Validate the token"
    url: "https://developers.cloudflare.com/turnstile/get-started/server-side-validation/"
---

# Turnstile widget modes, hostnames and keys

**Account → Turnstile → Add widget**

Bind a widget to permitted domains and separate public rendering from server validation.

- Enter **Widget name**. Where **Region** is offered, choose for the visitors solving the check. The region cannot be changed on that widget later.

- Under **Hostname management** add a bare hostname without wildcard, protocol, port or path. `example.com` covers its subdomains. Use a narrower name for a single application.

- **Managed** decides when interaction is needed. **Non-Interactive** shows progress without a click. **Invisible** hides the widget. Choose **Create**.

![Public Sitekey → Browser widget → One-time token / Token + secret → Siteverify → Check hostname](./assets/diagram.svg)

- Use the **Sitekey** in the public integration. Store the **Secret Key** only on the server. Require Siteverify success and compare the returned hostname and expected action.

- Tokens expire after five minutes and work once. Request a fresh token after expiry or reuse. Change permitted domains under the widget’s **Settings**.
