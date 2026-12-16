---
name: capture-one-export-recipes
title: "Simultaneous Export Recipes and output sizing"
description: "Highlight a recipe to edit its settings. Check its box to include it in the export. These selections are independent."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Export Recipes", "ICC Profile", "Scale", "Edit Selected"]
sources:
  - title: "Export Recipes"
    url: "https://support.captureone.com/hc/en-us/articles/360021057158-Export-Recipes"
  - title: "Modifying file settings when exporting images"
    url: "https://support.captureone.com/hc/en-us/articles/360002629917-Modifying-file-settings-when-exporting-images"
  - title: "Export overview"
    url: "https://support.captureone.com/hc/en-us/articles/4403021653649-Export-overview"
  - title: "Can’t export multiple images in Capture One"
    url: "https://support.captureone.com/hc/en-us/articles/30973425948445-Can-t-export-multiple-images-in-Capture-One"
---

# Simultaneous Export Recipes and output sizing

Highlight a recipe to edit its settings. Check its box to include it in the export. These selections are independent.

1. Select the variants, enable **Edit All Selected** with **⇧⌘E** (Windows **Ctrl+Shift+E**) and click **Export**. In **Export Recipes** click **+** or duplicate a recipe.

2. Highlight the first recipe. Under **Format & Size**, choose JPEG, sRGB and a long-edge pixel limit. In a second recipe choose 16-bit TIFF, a delivery ICC profile and **Fixed 100%** for full cropped pixels.

![3 variants (Edit Selected on) · 2 recipes (Both checked) · 6 files (3 JPEG + 3 TIFF)](./assets/controls.svg)

3. At fixed 100%, Resolution changes print metadata. At a specified print length, pixels equal inches × ppi. For example 10 in at 300 ppi requires 3000 px.

4. Check both recipes and click **Export** once. Three variants and two recipes generate six files. Use **⌘D** (Windows **Ctrl+D**) to repeat the last export settings without opening the dialog.
