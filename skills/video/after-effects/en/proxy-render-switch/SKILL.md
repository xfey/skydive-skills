---
name: after-effects-proxy-render-switch
title: "Proxy creation and render-time source selection"
description: "Render and attach reduced-resolution proxies, then choose original or proxy media per queue item."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Create Proxy", "Render Queue", "Post-Render Action", "full resolution"]
sources:
  - title: "Working with footage items in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-footage-items/manage-footage-items/footage-items.html"
  - title: "Basics of rendering and exporting in After Effects CC"
    url: "https://helpx.adobe.com/after-effects/desktop/render-and-export/basics-of-rendering-and-exporting/basics-rendering-exporting.html"
---

# Proxy creation and render-time source selection

A proxy follows the Project item into every composition that uses it. Keep its duration, frame rate and aspect ratio aligned.

1. Select a heavy clip or precomp in **Project**. Choose `File > Create Proxy > Movie`. The new queue item already has **Post-Render Action > Set Proxy**.

2. Open **Render Settings**. Choose **Resolution > Quarter** for a 3840 × 2160 source to get 960 × 540. Use the whole duration and original frame rate.

![Project switch · Original · Quarter size · Final render](./assets/diagram.svg)

3. Set **Output Module > QuickTime** and a lightweight codec such as **Apple ProRes 422 Proxy** for opaque footage. For transparent graphics use an alpha-capable codec and **RGB + Alpha**.

4. Choose **Output To** and click **Render**. The filled box beside the Project item indicates an active proxy. Click the box to compare with the original.

5. For delivery open the master’s **Render Settings**. Set **Proxy Use > Use No Proxies** and **Resolution > Full**. This keeps the working proxy attached for later edits.
