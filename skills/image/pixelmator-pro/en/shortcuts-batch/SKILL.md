---
name: pixelmator-pro-shortcuts-batch
title: "Shortcuts batches and HDR conversions"
description: "Chain Pixelmator Pro actions, carry HDR data through a PXD intermediate and save separate outputs."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Shortcuts", "Convert Image", "HDR", "batch"]
sources:
  - title: "Automate tasks in Pixelmator Pro"
    url: "https://support.pixelmator.com/pixelmator-pro-user-guide/pixelmator-pro-basics/automate-tasks-in-pixelmator-pro"
  - title: "Working with HDR images using Shortcuts"
    url: "https://support.pixelmator.com/faq-pixelmator-pro/advanced-workflows/working-with-hdr-images-using-shortcuts"
  - title: "Working with HDR content in Pixelmator Pro"
    url: "https://support.pixelmator.com/faq-pixelmator-pro/advanced-workflows/working-with-hdr-content-in-pixelmator-pro"
---

# Shortcuts batches and HDR conversions

1. In **Shortcuts** on Mac create a shortcut with `⌘N`. Search the action library for **Pixelmator Pro**. Use its conversion action when you need Pixelmator format options.

2. Add **Select Files** with multiple selection enabled or receive files from Finder. For per-file naming place processing and saving inside **Repeat with Each** and pass Repeat Item as the input.

3. A single Convert Image step can lose HDR because it lacks an explicit HDR output switch. For HDR first convert the input to **PXD**.

![Input files / PXD with HDR / HDR JPEG](./assets/diagram.svg)

4. Expand **Show More** in that first action and enable **Load HDR Content**. Place additional Pixelmator edits after this conversion and feed each action the previous result.

5. Add a second Pixelmator conversion from the processed PXD to **JPEG** or another HDR-capable format. Connect **Save File** to that second result and choose an output folder.

6. Run with a small selection. Reopen an output with HDR loading on and compare highlights. If a PXD is saved instead, check which conversion’s variable feeds Save File.
