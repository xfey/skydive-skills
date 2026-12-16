---
name: affinity-designer-placed-documents
title: "Placed artboards, page boxes and PDF passthrough"
description: "Display a chosen page inside another design and control how a placed PDF reaches output."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Artboard", "Page Box", "PDF Passthrough", "Place"]
sources:
  - title: "Affinity Designer 2 · Placing content"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Media/placeImages.html"
  - title: "Affinity Designer 2 · Move Tool"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Tools/tools_move.html"
  - title: "Affinity Designer 2 · Resource Manager"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Media/resourceManager.html"
---

# Placed artboards, page boxes and PDF passthrough

Display a chosen page inside another design and control how a placed PDF reaches output.

1. Use **File > Place** and select a document. Click for its default size or drag to size it inside a host artboard. With **Move Tool (V)** select the placed document to reveal its context controls.

2. For a multi-artboard Designer file use **Artboard** to choose the nested view. It remains a placed document. For multipage PDFs use **Spread** and duplicate the placed object to display multiple pages.

![Placed artboards, page boxes and PDF passthrough · Artboard · Page Box · PDF Passthrough](./assets/controls.svg)

3. Use **Page Box** to choose the trim or bleed extent. **PDF Passthrough > Passthrough** preserves supported PDF content on PDF export even though Designer shows a bitmap preview while editing.

4. Changing a placed PDF’s layer visibility switches it to **Interpret**. Editing an embedded PDF converts it to an Affinity document and ends passthrough. For linked content update its source through **Window > Resource Manager**.
