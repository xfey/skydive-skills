---
name: sketch-path-surgery
title: "Open paths, Scissors and Join"
description: "Remove individual segments, reconnect endpoints and reverse path direction for arrows."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Scissors", "Open Path", "Close Path", "Join", "Reverse Order"]
sources:
  - title: "Vector editing"
    url: "https://www.sketch.com/docs/designing/vector-editing/"
  - title: "Editing shapes"
    url: "https://www.sketch.com/docs/designing/shapes/editing-shapes/"
---

# Open paths, Scissors and Join

Press **V** to place vector points. Press **Return** before reaching the first point to leave an open path. Re-enter editing to extend either end.

- Use **Layer → Path → Close Path** in point editing to connect the endpoints. On a closed shape use **Open Path** to break the closure.

- In **Settings → Layers**, the opposite endpoint preference determines whether clicking that point selects it or closes the path.

![A cut segment leaves two endpoints that Close Path can reconnect](./assets/path-surgery.svg)

- For a specific cut, select the shape and choose **Layer → Path → Scissors**. Click each segment to remove. Insert extra points first to delimit a shorter cut.

- Select two or more open paths for **Layer → Path → Join**. The bottom path stays put while paths above it may move to meet it.

- **Layer → Path → Reverse Order** exchanges start and end. This reverses an end arrow and changes which end accepts the next point.
