---
name: lightroom-classic-metadata-sidecars
title: "Metadata presets, XMP and ACR sidecars"
description: "Metadata presets batch-apply selected fields, while file commands transfer settings between the catalog and disk."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Metadata", "XMP", "ACR", "IPTC"]
sources:
  - title: "Metadata basics and actions in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/organize-photos-in-lightroom-classic/metadata-basics-actions.html"
  - title: "Save metadata to external sidecar files"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/organize-photos-in-lightroom-classic/create-xmp-acr-files.html"
  - title: "Advanced metadata actions in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/organize-photos-in-lightroom-classic/advanced-metadata-actions.html"
---

# Metadata presets, XMP and ACR sidecars

The **Metadata** panel in Library lists batch fields under **Preset > Edit Presets**. Fill and check only shared IPTC fields. A checked empty field can clear an existing value.

1. Apply the preset to a Grid selection. **Metadata > Sync Metadata** instead copies checked fields from the active photo to the rest.
2. **Cmd+S** (Windows **Ctrl+S**) runs **Metadata > Save Metadata to File** in Library. Proprietary raw files get adjacent XMP files. DNG, JPEG and TIFF can store metadata internally.

![Catalog · XMP · IPTC · ACR · AI edits](./assets/controls.svg)

3. For continuous writes, open **Lightroom Classic** (Windows **Edit**) **> Catalog Settings > Metadata > Automatically write changes into XMP**. Since 15.0 heavy edits can also produce an **.acr** sidecar. Keep it with the source and XMP.
4. **Metadata > Read Metadata from File** reverses the direction and replaces corresponding catalog values. Collection membership and virtual copies still require the catalog.
