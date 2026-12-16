---
name: capture-one-keywords-xmp
title: "Keyword hierarchies and XMP synchronization"
description: "The Keyword Library holds reusable vocabulary. Keywords on a variant are assignments that can travel in an XMP sidecar."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Keywords", "Keyword Library", "XMP", "Metadata"]
sources:
  - title: "Hierarchical keywords"
    url: "https://support.captureone.com/hc/en-us/articles/360002544338-Hierarchical-keywords"
  - title: "Keyword library"
    url: "https://support.captureone.com/hc/en-us/articles/360002544378-Keyword-library"
  - title: "Metadata in XMP sidecar files"
    url: "https://support.captureone.com/hc/en-us/articles/360002544898-Metadata-in-XMP-sidecar-files"
---

# Keyword hierarchies and XMP synchronization

The Keyword Library holds reusable vocabulary. Keywords on a variant are assignments that can travel in an XMP sidecar.

1. In **Keywords**, enter a parent, **>**, then a child and press **Return** (Windows **Enter**). Use **<** for child-first input.

2. Drag terms in **Keyword Library** to reorganize branches. Removing an assigned parent with **×** in Keywords also removes its assigned children.

![Hierarchy (Parent → child) · Load (XMP → Catalog) · Full Sync (XMP ↔ Catalog)](./assets/controls.svg)

3. In **Capture One > Settings** (Windows **Edit > Preferences**), find **Metadata > Auto Sync Sidecar XMP**. **Load** reads external changes. **Full Sync** also writes sidecars.

4. With automatic sync off, use **Image > Load Metadata** to read or **Sync Metadata** for a two-way update on selected files. XMP does not carry Capture One masks.
