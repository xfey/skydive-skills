---
name: word-drawing-selection
title: "Drawing canvas, connectors and Selection Pane order"
description: "Attach connector endpoints to shapes, select obscured objects and adjust stacking independently of grouping."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Drawing Canvas", "Connectors", "Selection Pane", "Group"]
sources:
  - title: "Add a drawing to a document | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/add-a-drawing-to-a-document"
  - title: "Select a shape or other object in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/select-a-shape-or-other-object-in-word"
  - title: "Wrap text and move pictures in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/wrap-text-and-move-pictures-in-word"
---

# Drawing canvas, connectors and Selection Pane order

A **drawing canvas** holds related shapes and their connectors. The **Selection Pane** exposes objects covered by other layers.

1. In Windows choose `Insert > Shapes > New Drawing Canvas` and draw inside it. Mac builds without that command can group floating shapes, but ordinary lines may need manual repositioning.

2. Pick an elbow or straight **Connector** in **Shapes > Lines**. Drag between connection points on the shapes. An attached endpoint follows its shape when the shape moves.

![Connections, stacking and visibility](./assets/drawing-selection.svg)

3. Open `Shape Format > Selection Pane` (Windows `Alt+F10`). Select an entry to reach a hidden shape, double-click to rename and use the eye control to hide or show it.

4. Use **Bring Forward** or **Send Backward** to move one layer. Shift-select floating objects and choose **Group** to transform them together. Change inline pictures to a floating wrap before grouping.
