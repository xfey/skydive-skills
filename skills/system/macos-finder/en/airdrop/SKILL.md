---
name: macos-finder-airdrop
title: "AirDrop discovery and transfer codes"
description: "Send a selection to a nearby Apple device and locate the acceptance or code prompt."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["AirDrop", "Contacts Only", "AirDrop Code"]
sources:
  - title: "Use AirDrop to send items to nearby Apple devices · Apple Support"
    url: "https://support.apple.com/guide/mac-help/use-airdrop-to-send-items-to-nearby-devices-mh35868/mac"
  - title: "Mac keyboard shortcuts · Apple Support"
    url: "https://support.apple.com/en-us/102650"
---

# AirDrop discovery and transfer codes

Send a selection to a nearby Apple device and locate the acceptance or code prompt.

1. `Go > AirDrop` (`⇧⌘R`) shows nearby recipients. Both devices need Wi-Fi and Bluetooth on and should start within 10 meters of each other.

2. On the receiving Mac open `Control Center > AirDrop`. Choose **Contacts Only** or **Everyone**. On iPhone or iPad, **Everyone for 10 Minutes** enables temporary discovery.

3. Drag the selected files onto the intended recipient in the AirDrop window. Alternatively, Control-click the selection and choose `Share > AirDrop`.

![Sender → ⇧⌘R → recipient · Recipient → Accept or get code · Same Apple Account → Automatic acceptance](./assets/diagram.svg)

4. If AirDrop is open in the recipient’s Finder, look there for **Accept** or **Decline**. Otherwise check the notification. Devices on the same Apple Account accept automatically.

5. On macOS 26.2 and later a noncontact transfer can request a code. The recipient chooses **Get AirDrop Code** and gives the displayed code to the sender to enter.

6. Check **Downloads** (`⌥⌘L`) on the receiving Mac. Depending on the item, the recipient may instead be offered an app such as Photos or a choice of destination.
