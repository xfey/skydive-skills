---
name: affinity-designer-symbol-sync
title: "Symbol instances and selective synchronization"
description: "Keep shared geometry linked while overriding a specific attribute on one instance."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Sync", "Local fill", "Detach", "Symbols"]
sources:
  - title: "Affinity Designer 2 · Symbols"
    url: "https://affinity.help/designer2/en-US.lproj/pages/SymbolsAssets/symbols.html"
  - title: "Affinity Designer 2 · Symbols panel"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Panels/symbolsPanel.html"
  - title: "Affinity Designer 2 · Keyboard shortcuts"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Symbol instances and selective synchronization

Keep shared geometry linked while overriding a specific attribute on one instance.

1. Select the artwork and use **Window > Symbols > Create** or **Layer > Create Symbol**, **⌘⇧K** (**Ctrl+Shift+K**). Drag the resulting thumbnail onto a page or another artboard for each instance.

2. With **Sync** enabled, expand a symbol in **Layers** and edit its contents. Changes propagate to linked instances. Drag a new layer into the symbol group to include it in the shared design.

![Symbol instances and selective synchronization · Sync · Local fill · Detach](./assets/controls.svg)

3. To vary only the fill, turn **Sync** off, change the child’s fill in one instance and turn **Sync** back on. Untouched attributes remain linked. A dashed orange bar marks locally edited content.

4. Select one instance and choose **Detach** to turn it into a standard object. Right-clicking the panel thumbnail and choosing **Delete Symbol** removes the definition and releases all its instances.
