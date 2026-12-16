---
name: cloudflare-pages-domains
title: "Pages apex domains and external subdomains"
description: "Register the hostname with Pages before pointing DNS at the deployment."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Pages", "Custom domains", "CNAME"]
sources:
  - title: "Cloudflare Docs · Custom domains"
    url: "https://developers.cloudflare.com/pages/configuration/custom-domains/"
  - title: "Cloudflare Docs · Preview deployments"
    url: "https://developers.cloudflare.com/pages/configuration/preview-deployments/"
---

# Pages apex domains and external subdomains

**Workers & Pages → Pages project → Custom domains → Set up a custom domain**

Register the hostname with Pages before pointing DNS at the deployment.

- Check the production `pages.dev` deployment first. Enter the exact custom hostname and choose **Continue**. The apex and `www` are separate mappings.

- For an apex such as `example.com`, use a Cloudflare zone in the same account with active Cloudflare nameservers. Review the proposed record before activation.

- For a subdomain on external DNS, create a CNAME at the current provider, e.g. `docs` to `project.pages.dev`. Remove conflicting address records at that name.

![Apex → Same-account zone → Pages / docs.example.com → External CNAME → project.pages.dev](./assets/diagram.svg)

- A CNAME alone without the Pages association can yield 522. For pending activation inspect CAA permissions and redirects or Access policies intercepting certificate validation.

- Wait for **Active** and test the custom hostname over HTTPS. If redirecting the production pages.dev address, restrict the source hostname to preserve preview URLs.
