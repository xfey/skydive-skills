---
name: premiere-pro-paste-attributes
title: "Paste Attributes: Effect Selection and Keyframe Timing"
description: "Copy selected fixed or standard effects to multiple clips and control keyframe spacing."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Paste Attributes", "copy effects", "keyframes", "Motion"]
sources:
  - title: "Copy and paste clip effects in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/apply-video-effects/copy-and-paste-clip-effects.html"
  - title: "Premiere keyboard shortcuts"
    url: "https://helpx.adobe.com/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# Paste Attributes: Effect Selection and Keyframe Timing

Paste Attributes transfers a snapshot of checked properties. Later changes to the original stay local.

1. Select the source timeline clip and copy with **Cmd+C** (Windows **Ctrl+C**). **Shift-click** destination clips to select several.

2. Press **Option+Cmd+V** (Windows **Ctrl+Alt+V**) for **Edit > Paste Attributes**. Expand video and audio sections and check only the effects to transfer.

3. Checked fixed effects such as **Motion**, **Opacity** and **Volume** replace the target values. Standard effects are appended, so repeated pastes can stack duplicates.

![Keyframe spacing on a shorter target](./assets/controls.svg)

4. Enable **Scale Attribute Times** to stretch keyframe timing to the target duration. Disable it to retain the original time spacing.

5. In **Effect Controls** (**Shift+5**) clear **Pin to Clip** in the panel menu to reveal keys beyond a shorter clip’s Out. Drag those keys back inside the visible interval.
