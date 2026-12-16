---
name: pages-thread-order
title: "Thread order, reassignment and unlinking"
description: "Reorder flow independently of box position and predict where text goes on unlinking."
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Layout Order", "Remove from Thread", "Reflow"]
sources:
  - title: "Link text boxes in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/link-text-boxes-tan6d9592dde/14.3/mac/1.0"
  - title: "Layer, group, and lock objects in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/layer-group-and-lock-objects-tan5eab46568/mac"
---

# Thread order, reassignment and unlinking

Reorder flow independently of box position and predict where text goes on unlinking.

1. Select a linked box, click its colored circle and choose `Layout Order` and a new number. Moving boxes on the same page alone leaves the reading sequence unchanged.

2. Moving a box to another page automatically adjusts thread numbering. Check the new sequence at the numbered circles before applying a manual order.

3. Choose another thread from the circle menu to reassign the frame. In a multi-box thread the text stays in the original flow. A sole box carries its content into the destination.

![Original — Three frames · Layout Order — Reflow text · Remove middle — Content retained](./assets/diagram.svg)

4. **Remove from Thread** empties a box and reflows text through the remaining frames. A sole box becomes a regular box retaining its text. Deleting that sole box deletes the content.

5. **Create New Thread** reuses a frame for a separate flow. ⌃-click and choose **Select All Text Boxes in Thread** for shared formatting. Locking one locks the entire thread.
