---
name: sketch-linked-json
title: "Linked JSON and nested layer names"
description: "Bind complete records to groups or instances so related text and images refresh together."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Linked Data", "JSON", "layer names", "Data"]
sources:
  - title: "Data"
    url: "https://www.sketch.com/docs/designing/data/"
  - title: "Adding and removing Sketch Data sources"
    url: "https://www.sketch.com/docs/interface-and-settings/mac-app-settings/data/"
  - title: "Aligning layers"
    url: "https://www.sketch.com/docs/designing/layer-basics/aligning-layers/"
---

# Linked JSON and nested layer names

**Sketch → Settings → Data → Add Data** accepts a local JSON file. Keep associated images beside it so one record can populate both images and text.

- Start with an array of records such as `[{"Photo":"a.png","Info":{"Title":"A"}},{"Photo":"b.png","Info":{"Title":"B"}}]`.

- Inside the destination group or component, name the image layer **Photo**, the subgroup **Info** and its text layer **Title**. Match spelling, case and nesting.

![A record’s nested keys map directly onto a layer tree](./assets/linked-json.svg)

- Select the parent and choose the JSON source under toolbar **Data** or the Control-click menu. For groups or multiple components use these routes instead of the Inspector.

- On a blank canvas, **Insert → Data** creates a group for linked fields. Use **Arrange → Make Grid** to repeat the group for more entries.

- Use **Layer → Data → Refresh Data** (⌃⇧D) on bound groups. If only one field stays empty, compare that layer’s full parent chain and the image filename with the record.
