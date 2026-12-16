---
name: cloudflare-tunnel-routes
title: "Published applications and tunnel origin TLS"
description: "Map a public hostname to a local service and verify the last TLS hop."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Tunnel", "Public Hostnames", "No TLS Verify"]
sources:
  - title: "Cloudflare Docs · Create a tunnel (dashboard)"
    url: "https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/get-started/create-remote-tunnel/"
  - title: "Cloudflare Docs · Origin parameters"
    url: "https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/configure-tunnels/origin-parameters/"
---

# Published applications and tunnel origin TLS

**Networking → Tunnels → Tunnel → Routes → Add route → Published application**

Map a public hostname to a local service and verify the last TLS hop.

- For a restricted app, create the matching Access application before publishing. A **Published application** route (formerly **Public Hostnames**) can otherwise make the service public.

- Enter subdomain and domain, plus a path restriction if needed. Set **Service URL** to `http://localhost:8080` for a listener on the connector machine.

- For another machine use a reachable endpoint such as `https://10.0.0.8:8443`. Inside a container, localhost refers to that container. Save and check for conflicting DNS records.

![app.example.com → Access → Cloudflare Tunnel → cloudflared → TLS · SNI → 10.0.0.8:8443](./assets/diagram.svg)

- Under **Edit route → Additional application settings → TLS**, set **Origin Server Name** to the name on the service certificate. Use **HTTP Host Header** separately for virtual hosting.

- **Disable TLS certificate verification** (No TLS Verify) suppresses origin identity checks. Prefer a trusted CA and correct name. Restore verification after diagnosing a certificate error.
