---
name: raycast-cloud-sync
title: "Choose Cloud Sync categories and check progress"
description: "Control what follows your account, what stays on each Mac and how to handle a stalled sync."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Cloud Sync", "Synced Content", "Synced Devices", "Pro"]
sources:
  - title: "Cloud Sync · Raycast Manual"
    url: "https://manual.raycast.com/cloud-sync"
  - title: "Import & Export · Raycast Manual"
    url: "https://manual.raycast.com/import-export"
---

# Choose Cloud Sync categories and check progress

Control what follows your account, what stays on each Mac and how to handle a stalled sync.

1. Run **Export Settings & Data** for a local backup. Sign into the same Pro account on each device under **Settings → Account**.

2. Open **Settings → Cloud Sync → Sync Preferences**. Pick categories such as **Snippets**, **Quicklinks** and **Window Management Layouts**, then turn on the top-right toggle and confirm.

3. Use **Synced Devices** to check connected devices. In **Synced Content** compare the local item count with the cloud total as each category catches up.

![Sync Preferences → Select categories · Synced Devices → Connected devices · Synced Content → Local count versus cloud](./assets/diagram.svg)

4. Enable synced extensions on each device. Credentials, passwords, script files and Clipboard History stay local even when their related settings sync.

5. Turn off one category in **Synced Content** to pause it. Turning off Cloud Sync for the device leaves local and cloud copies but resets that device’s sync state.

6. If progress stalls, use **Retry** when offered or restart Raycast. Re-enabling sync starts a fresh comparison that can replace local edits.
