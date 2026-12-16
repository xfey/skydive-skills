---
name: capture-one-retether-preview
title: "ReTether recovery and incoming preview timing"
description: "ReTether controls file transfer after a break. Auto Select controls which incoming file takes over the Viewer."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["ReTether", "Auto Select New Capture", "Auto Pause"]
sources:
  - title: "ReTether"
    url: "https://support.captureone.com/hc/en-us/articles/14075830227229-ReTether"
  - title: "Selecting the appropriate capture preview"
    url: "https://support.captureone.com/hc/en-us/articles/360002556797-Selecting-the-appropriate-capture-preview"
---

# ReTether recovery and incoming preview timing

ReTether controls file transfer after a break. Auto Select controls which incoming file takes over the Viewer.

1. For the USB workflow (16.3+), enable **ReTether** under **Settings > Capture** on a supported Canon or Nikon setup. Start connected with a card installed.

2. Shoot to the card while disconnected for up to two hours. Reconnect to import intervening captures with Next Capture Naming and Adjustments. Shooting during transfer can change counter order.

![Connected (USB) · Disconnected (Card · up to 2 h) · Reconnect (Import missing frames)](./assets/controls.svg)

3. Under **Camera > Auto Select New Capture**, use **Never** to pin the selection or **Immediately** for the fastest preview. **Auto Pause** lets inspection interrupt preview switching while capture continues.

4. **When Fully Ready** (formerly **When Ready**) waits for adjustments. **When Preview Is Ready** (16.8+) shows a preview while heavier AI edits finish.
