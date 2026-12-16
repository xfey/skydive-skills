---
name: affinity-designer-artboard-nesting
title: "Artboard bounds and nested content"
description: "Size a board from a selection, move children between boards and retain a nested frame."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Selection", "Insert Artboard", "Reparenting", "Artboard Tool"]
sources:
  - title: "Affinity Designer 2 · Adding and removing artboards"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Artboards/artboards_addDelete.html"
  - title: "Affinity Designer 2 · Moving artboard content"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Artboards/artboards_objectControl.html"
  - title: "Affinity Designer 2 · About artboards"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Artboards/artboards_about.html"
  - title: "Affinity Designer 2 · Placing content"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Media/placeImages.html"
---

# Artboard bounds and nested content

Size a board from a selection, move children between boards and retain a nested frame.

1. In **File > New**, enable **Create artboard** for the first board. To match existing artwork, choose **Artboard Tool > Size > Selection**, then **Insert Artboard**. **Document** uses the original page size. Drag on the pasteboard for a custom rectangle.

2. **⌘-click** (**Ctrl+click**) on the page with the tool to enter dimensions and choose an anchor. For a nonrectangular boundary select one shape and use **Layer > Convert Object to Artboard**.

![Artboard bounds and nested content · Selection · Insert Artboard · Reparenting](./assets/controls.svg)

3. Objects drawn inside are nested and clipped at the board edge. Enable **Layers > Edit All Layers** and drag artwork onto another board to change its parent. Expand the target row to see the new nesting.

4. For a nested frame, choose **Layer > Convert Artboard to Object** and drag the resulting container onto the outer board’s name. Its children stay together. To display a board from another file, use **File > Place**, then pick **Artboard** on the context toolbar.
