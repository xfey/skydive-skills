---
name: raycast-history-privacy
title: "Exclude apps and set clipboard retention"
description: "Stop future recording from selected apps and remove previously captured data separately."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Clipboard History", "Disabled Applications", "Keep history for", "Delete Entry"]
sources:
  - title: "Clipboard History · Raycast Manual"
    url: "https://manual.raycast.com/clipboard-history"
  - title: "Cloud Sync · Raycast Manual"
    url: "https://manual.raycast.com/cloud-sync"
---

# Exclude apps and set clipboard retention

Stop future recording from selected apps and remove previously captured data separately.

1. Press `⌘,` and open **Clipboard History → Disabled Applications**. This is the list of apps whose clipboard changes Raycast ignores.

2. Click **+** to add a password manager. **Passwords** and **Keychain Access** are already included. Check the actual source if copying from a browser.

3. For an existing item, run **Clipboard History**, highlight it and use `⌘X` for **Delete Entry**.

![Disabled Applications → Skip new copies · Delete Entry → Remove one saved item · Keep history for → Set the retention period](./assets/diagram.svg)

4. For a batch open `⌘K → Delete Entries…` and choose the time window. **Delete All Entries** has a wider scope.

5. In **Settings → Clipboard History → Keep history for**, choose **1 Day** through **3 Months**. Pro adds **6 Months**, **1 Year** and **Unlimited** by explicit selection.

6. History stays local to the Mac. **Save Universal Clipboard Items Immediately** also records incoming Apple device copies before you paste them.
