---
name: powertoys-borders-connect
title: "Pair computers with Mouse Without Borders"
description: "Connect up to four computers and diagnose connection state before changing a key."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Mouse Without Borders", "Security key", "Device layout"]
sources:
  - title: "Mouse Without Borders · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/mouse-without-borders"
---

# Pair computers with Mouse Without Borders

Connect up to four computers and diagnose connection state before changing a key.

1. On computers sharing a network, enable **PowerToys Settings > Mouse Without Borders**. On the first PC note **Local machine’s host name**.

2. Select **New key** on the first PC. Generating another key resets current connections, so reuse the same key for additional PCs.

3. On the second PC enter the first PC’s host name and **Security key**, then choose **Connect**. Repeat for each additional computer.

![First PC — Host + key → Second PC — Connect → Green — Connected](./assets/diagram.svg)

4. Check **Device layout**. Blue indicates handshaking, green connected and brown an invalid key. Correct mismatched credentials and use **Refresh connections**.

5. **Same subnet only** limits eligible peers. To control an elevated window or lock screen, the controlled PC needs **Use Service**, enabled from elevated PowerToys.
