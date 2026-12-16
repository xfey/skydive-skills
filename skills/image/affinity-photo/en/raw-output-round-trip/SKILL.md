---
name: affinity-photo-raw-output-round-trip
title: "Linked and embedded RAW round-trips"
description: "Choose an output on first development and reopen sensor data beneath existing Photo adjustments."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["RAW", "Develop Persona", "Serif Labs", "RAW layer (Linked)", "RAW layer (Embedded)", "Pixel"]
sources:
  - title: "Affinity Photo 2 · Opening a raw image"
    url: "https://affinity.help/photo2/en-US.lproj/pages/GetStarted/openRaw.html"
  - title: "Affinity Photo 2 · Developing a raw image"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Raw/raw.html"
---

# Linked and embedded RAW round-trips

Choose an output on first development and reopen sensor data beneath existing Photo adjustments.

1. For editable RAW, set **Settings > Assistant > Develop Assistant > RAW Engine** to **Serif Labs**. Open the RAW with **File > Open**. Choose **Output** on first development. The choice is locked when you return.

2. **RAW layer (Linked)** reads the original at its external location. **RAW layer (Embedded)** stores a copy in the document, increasing file size but keeping the source with it.

![Linked and embedded RAW round-trips · RAW layer (Linked) · RAW layer (Embedded) · Pixel](./assets/controls.svg)

3. **Pixel** produces a rendered pixel layer. Opening that layer in Develop processes rendered values. For RAW output precision use **Develop Assistant Settings > RAW output format** to choose 16-bit RGB or 32-bit HDR.

4. Click **Develop**. In **Layers**, double-click a RAW thumbnail to return. Toggle **Show All Layers** to evaluate edits through the Photo adjustments or in isolation, then develop again.
