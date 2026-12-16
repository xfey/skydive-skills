---
name: macos-shortcuts-privacy-permissions
title: "Per-shortcut privacy and advanced permissions"
description: "Revoke a saved grant and distinguish app-wide script and data-sharing controls."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Reset Privacy", "Allow Running Scripts", "Allow Sharing Large Amounts of Data"]
sources:
  - title: "Adjust privacy settings · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/adjust-privacy-settings-apd961a4fc65/7.0/mac/26"
  - title: "Advanced Shortcuts settings · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/advanced-shortcuts-settings-apdfeb05586f/7.0/mac/26"
---

# Per-shortcut privacy and advanced permissions

Revoke a saved grant and distinguish app-wide script and data-sharing controls.

1. Run the shortcut with `⌘R`. When data access is requested, choose **Allow Once**, **Always Allow** or **Don’t Allow** for the indicated content.

2. Open the shortcut’s info button and click **Privacy**. This tab can be absent when the shortcut has no data access.

3. Deselect a specific permission such as Location or Safari. Click **Reset Privacy** to remove all data permissions for this shortcut.

![Allow Once — Current run · Privacy — Reset Privacy · Advanced — Scripts • Large data](./assets/diagram.svg)

4. Open `Shortcuts > Settings > Advanced`. **Allow Running Scripts** enables script actions across the app. macOS can separately ask for permission to control another app.

5. **Allow Sharing Large Amounts of Data** enables larger transfers. It leaves per-shortcut access choices and macOS file permissions in place.
