---
name: powertoys-borders-clipboard
title: "Share clipboard items and files between PCs"
description: "Distinguish text sharing, single-file transfer and cross-machine drag restrictions."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Mouse Without Borders", "Share clipboard", "Transfer file"]
sources:
  - title: "Mouse Without Borders · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/mouse-without-borders"
---

# Share clipboard items and files between PCs

Distinguish text sharing, single-file transfer and cross-machine drag restrictions.

1. On the paired computers open **PowerToys Settings > Mouse Without Borders**. Enable **Share clipboard**.

2. Copy text with **Ctrl+C**, cross to the destination PC, focus a text field there and press **Ctrl+V**. Shared items become available across the connected group.

3. Enable **Transfer file** to copy a single file through the clipboard. The size limit for copy and paste is 100 MB.

![Source — Ctrl + C → Clipboard file — One · ≤100 MB → Destination — Ctrl + V](./assets/diagram.svg)

4. Drag and drop accepts one local file. Network files cannot be dragged across computers. Zip folders or multiple files into one archive before transfer.

5. Enable **Show clipboard and network status messages** to see transfer activity. If the keyboard stays behind, leave the full-screen remote desktop or virtual machine on the source PC.
