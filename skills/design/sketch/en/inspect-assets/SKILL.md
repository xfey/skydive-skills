---
name: sketch-inspect-assets
title: "Web Inspect, assets and design tokens"
description: "Measure nested layers in the browser, copy CSS and download individual assets, ZIP bundles or tokens."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Inspect", "developer handoff", "CSS", "JSON", "tokens"]
sources:
  - title: "Inspect"
    url: "https://www.sketch.com/docs/developer-handoff/inspect/"
  - title: "Export"
    url: "https://www.sketch.com/docs/developer-handoff/export/"
  - title: "Web app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/web/"
---

# Web Inspect, assets and design tokens

Open the Workspace file in the browser and click **Inspect** (I). Viewers need **Can download and inspect**. Use the Layer List to select obscured layers.

- Select a reference layer and hover another for distances. Hold **⌘** while hovering to look inside groups. For an instance use **Open Component Source** to inspect the original.

- Use **Copy CSS** at the top of the Inspector. Click a color label to copy the chosen format or a shared style heading to copy its name and path.

![One selection exposes measurements and CSS while document details exposes batch downloads](./assets/inspect-assets.svg)

- For a selected layer click **Export as**, set resolution, prefix or suffix and format, then **Export**. Add rows for multiple outputs.

- Use **Document Details → Export Assets → Download Assets (ZIP)** for all prepared assets. If disabled, add slices or use **Make Exportable** in the Mac document.

- Under **Document Details → Export Design Tokens**, colors support CSS or JSON and RGB, hex or HSL. Layer Styles and Text Styles require JSON. Click **Download Tokens**.
