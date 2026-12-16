---
name: cloudflare-tunnel-connectors
title: "Dashboard-managed tunnels and connector tokens"
description: "Connect cloudflared to Cloudflare and distinguish connector health from service reachability."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Cloudflare Tunnel", "cloudflared", "Connectors"]
sources:
  - title: "Cloudflare Docs · Create a tunnel (dashboard)"
    url: "https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/get-started/create-remote-tunnel/"
  - title: "Cloudflare Docs · Tunnel tokens"
    url: "https://developers.cloudflare.com/tunnel/reference/tunnel-tokens/"
---

# Dashboard-managed tunnels and connector tokens

**Account → Networking → Tunnels → Create a tunnel**

Connect cloudflared to Cloudflare and distinguish connector health from service reachability.

- Older Zero Trust navigation uses **Networks → Connectors → Cloudflare Tunnels**. Select **Cloudflared** when prompted, name the tunnel and choose **Create Tunnel**.

- Select the connector machine’s OS and architecture. Copy the generated installation command and run it on the machine that can reach the service. It installs or registers the connector with a tunnel token.

- Keep the command private. Anyone holding that token can run a connector for this tunnel. Cloudflared opens outbound connections, so the app needs no public inbound port.

![cloudflared → Outbound tunnel → Healthy / cloudflared → Closed local port → 502](./assets/diagram.svg)

- Wait for the connection and **Continue**. **Healthy** describes the connector’s connection to Cloudflare. A 502 can still indicate an unreachable local listener or wrong protocol.

- In **Overview → Tunnel token** manage credentials. For redundancy, use replicas with equivalent origin access. After rotation update each installation before restarting its connector.
