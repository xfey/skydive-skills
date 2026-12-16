---
name: cloudflare-private-routes
title: "Private tunnel routes and split tunneling"
description: "Route enrolled devices to a private network without publishing a public application."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Zero Trust", "CIDR", "Cloudflare One Client"]
sources:
  - title: "Cloudflare Docs · Create a tunnel (dashboard)"
    url: "https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/get-started/create-remote-tunnel/"
  - title: "Cloudflare Docs · Split Tunnels"
    url: "https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/configure/route-traffic/split-tunnels/"
---

# Private tunnel routes and split tunneling

**Account → Networking → Routes → Create route → Tunnel CIDR**

Route enrolled devices to a private network without publishing a public application.

- Choose a connected tunnel whose cloudflared host can reach the target. Enter a host route such as `10.0.0.8/32` or the smallest required subnet under **Network**.

- Choose the appropriate virtual network where offered and **Create route**. Separate overlapping IP ranges with distinct virtual networks.

- Open **Zero Trust → Team & Resources → Devices → Device profiles → General profiles → Configure** for the Cloudflare One Client profile. Use a mode that carries device traffic. A DNS-only mode cannot route application packets.

![Enrolled device → Split Tunnels → Gateway → 10.0.0.8/32 → cloudflared → Private service](./assets/diagram.svg)

- Under **Split Tunnels**, Include mode needs the target CIDR. In Exclude mode check for a broader exclusion such as `10.0.0.0/8` and narrow it while retaining other local exclusions.

- Test the private IP before a private hostname. If the IP works, review internal DNS resolution. Apply Gateway network policies for identity and port restrictions.
