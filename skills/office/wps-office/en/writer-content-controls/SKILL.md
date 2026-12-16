---
name: wps-office-writer-content-controls
title: "Content control properties and form protection"
description: "Define list values and limit edits to form inputs in supported desktop editions."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Writer", "Display name", "Value", "Form filling"]
sources:
  - title: "WPS Docs Drop-Down List Content Control Feature Usage Guide"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2104741995829907458-wps-docs-drop-down-list-content-control-feature-usage-guide"
  - title: "WPS Docs Control Properties Feature Usage Guide"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2104742023596199937-wps-docs-control-properties-feature-usage-guide"
  - title: "WPS Docs Restrict Editing Feature User Guide"
    url: "https://help.wps.com/c/wps-docs-review-commenting/2104741985713246209-wps-docs-restrict-editing-feature-user-guide"
---

# Content control properties and form protection

On the Windows Writer ribbon choose `Tools > Developer Tools > Drop-Down List Content Control`. Mac builds without the Developer tab need the Windows editor for this setup.

1. Select the control and open **Control Properties**. Add each display name and its associated value. Reorder the items in the desired reading order where available.

2. A drop-down limits input to listed choices. A combo box can also accept typed text. Exit design mode to test the list.

![Display name · Value · Form filling](./assets/writer-content-controls.svg)

3. Distinguish a lock against deleting the control from one that prevents editing its contents. The latter can block the intended input.

4. In `Review > Restrict Editing` choose form filling and start enforcement for compatible form fields. Test the actual field type before distributing the protected file.
