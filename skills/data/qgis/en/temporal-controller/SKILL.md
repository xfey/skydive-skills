---
name: qgis-temporal-controller
title: "Temporal Controller intervals and animation export"
description: "Map feature timestamps to frame windows and export an ordered image sequence."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Fixed range", "Animated", "Cumulative range", "Temporal", "Dynamic Temporal Control"]
sources:
  - title: "QGIS 3.44 · Map view"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/map_views/map_view.html#the-temporal-controller-panel"
  - title: "QGIS 3.44 · Vector layer properties"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/vector_properties.html#temporal-properties"
---

# Temporal Controller intervals and animation export

Temporal navigation tests the overlap of each layer or feature interval with the frame’s time window.

1. In **Layer Properties → Temporal** enable **Dynamic Temporal Control**. Choose **Single Field with Date/Time** for timestamps or separate start and end fields for intervals. Set a duration for point events when needed.

2. Open **View → Panels → Temporal Controller**. Use fixed range navigation for one window or **Animated temporal navigation** for a sequence. Set **Range** from the layers or enter endpoints.

![Time windows across three frames](./assets/controls.svg)

3. **Step** sets the time represented per frame. Playback frame rate changes viewing speed. **Cumulative range** holds the start fixed while the end advances.

4. Scrub the slider and use **Export Animation**. Set extent, image size and a filename template such as `frame_####.png`. The number signs become padded frame numbers.
