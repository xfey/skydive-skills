---
name: sketch-data-refresh
title: "Data feeds, random order and refresh"
description: "Populate text and image layers from built-in or local feeds and refresh individual overrides."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Data", "Refresh Data", "randomize", "images", "TXT"]
sources:
  - title: "Data"
    url: "https://www.sketch.com/docs/designing/data/"
  - title: "Adding and removing Sketch Data sources"
    url: "https://www.sketch.com/docs/interface-and-settings/mac-app-settings/data/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# Data feeds, random order and refresh

Use **Insert → Data** to create layers or **Layer → Data** to populate existing ones. Built-ins include names, cities, profile pictures and linked profiles.

- Choose text for text layers and images for shapes or image layers. In a component instance, click the **Data** button beside the individual override.

- Add a one-value-per-line .txt file or a folder of JPG, PNG, TIFF, GIF or WebP images in **Sketch → Settings → Data → Add Data**. Re-add a moved source.

![Ordered records keep file order while random insertion samples the list](./assets/data-refresh.svg)

- Random insertion is on by default. Clear **Insert Data at Random** in the Data menu to follow source order. Settings checkboxes control source visibility.

- Select bound layers and use **Layer → Data → Refresh Data** (⌃⇧D). **⇧⌘D** refreshed data through v87. It now duplicates behind. In **Images**, refresh one row or the whole section.

- **Layer → Data → Disconnect from Data Source** keeps the last inserted content. It cannot recover the text or image that preceded the link.
