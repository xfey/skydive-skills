---
name: capture-one-tether-routing
title: "Tethered camera control, folders and filenames"
description: "Set the capture directory before building filenames from its name. Switching folders can then update both together."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Tether", "Camera Controls", "Camera Settings", "Next Capture Location", "Next Capture Naming"]
sources:
  - title: "Tool Tabs: Tether"
    url: "https://support.captureone.com/hc/en-us/articles/7618979247389-Tool-Tabs-Tether"
  - title: "Changing location for storing captured images"
    url: "https://support.captureone.com/hc/en-us/articles/360002554438-Changing-location-for-storing-captured-images"
  - title: "Naming images when capturing"
    url: "https://support.captureone.com/hc/en-us/articles/360002550337-Naming-images-when-capturing"
  - title: "Tokens and their definitions"
    url: "https://support.captureone.com/hc/en-us/articles/360002578618-Tokens-and-their-definitions"
---

# Tethered camera control, folders and filenames

Set the capture directory before building filenames from its name. Switching folders can then update both together.

1. Choose **File > New Session**. Connect a supported camera and select it under **Tether > Camera**. Set ISO, shutter and aperture there. **Camera Settings** lists additional controls the body exposes.

2. In **Next Capture Location**, choose **Choose Folder**. Create a subfolder under Capture, then select **Set as Capture Folder**. Use the destination list to return to earlier folders.

![Camera (ISO · f · t) · Location (Capture → A) · Naming (A_0001 → A_0002)](./assets/controls.svg)

3. In **Next Capture Naming > Format > …**, insert **[Destination Folder Name]_[4 Digit Counter]**. Type the underscore between tokens. The Name field only contributes when its token is present.

4. Click the round **Capture** button. A later destination change routes incoming files only. Use **Library > Session Favorites** to retain quick access to previous destinations.
