---
name: keynote-boolean-shapes
title: "Unite, Intersect, Subtract and Exclude shapes"
description: "Combine overlapping shapes into a new contour using the overlap and layer order."
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Unite", "Intersect", "Subtract", "Exclude"]
sources:
  - title: "Combine or break apart shapes in Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/combine-or-break-apart-shapes-tane80cfd59d/16.0/mac/1.0"
  - title: "Keyboard shortcuts for Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/keyboard-shortcuts-tanfde4a3e6d/mac"
---

# Unite, Intersect, Subtract and Exclude shapes

Combine overlapping shapes into a new contour using the overlap and layer order.

1. ⇧-click two touching or overlapping shapes. Open `Format > Arrange` and use the buttons at the bottom. Duplicate the originals with ⌘D if you need their separate paths later.

2. **Unite** combines both filled areas into one shape, removing the internal boundary.

3. **Intersect** keeps just the shared region. A shape can thus trim a second shape to its own outline.

![Unite — Both areas · Intersect — Overlap · Subtract — Back only · Exclude — Outside overlap](./assets/diagram.svg)

4. **Subtract** cuts the front shape out of the back shape. Bring the cutter forward with ⇧⌘F before selecting both. Selection order alone does not swap the result.

5. **Exclude** removes only the shared region and keeps both outer portions. With one shape wholly inside the other, the result has a hole.
