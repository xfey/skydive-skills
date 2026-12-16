---
name: pixelmator-pro-photos-extension
title: "Photos extension and editable round trips"
description: "Send changes back to the Photos library with a sidecar or a flattened result."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Photos", "extension", "sidecar", "Preserve Edits"]
sources:
  - title: "Use the Pixelmator Pro Photos extension on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pix548951c80/mac"
  - title: "Edit from the Photos app in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-ca/guide/pixelmator-pro/pixf6ab30a2f/mac"
---

# Photos extension and editable round trips

1. In **Photos** double-click a library item and click **Edit**. Choose `More > Pixelmator Pro` in the toolbar to enter the extension.

2. If missing, choose **Manage**. In System Settings find Extensions, click the info button beside Photos Editing and turn on Pixelmator Pro.

3. Use layers, masks and color adjustments in the extension. Click **Save Changes** when ready to return the edit to Photos.

![Photos library / Editable sidecar / Flattened save](./assets/diagram.svg)

4. Choose **Preserve Edits** to create a sidecar. Reopen the photo through the same extension or Pixelmator Pro to modify layer settings later.

5. Choose **Save Flattened** to merge layers in the original file format. The rendered appearance remains, but individual Pixelmator settings cannot be reopened from that result.

6. From the standalone app use `File > New From Photos` (⌥⌘N), then `File > Modify Original in Photos`. The Editing setting under Preserve Edits controls sidecar creation for this route.
