---
name: illustrator-dynamic-symbols
title: "Dynamic Symbols: instance overrides and shared geometry"
description: "Dynamic Symbols allow local fill and stroke changes while keeping instance geometry linked to one definition."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Dynamic Symbols, instances, overrides, symbol definition]
sources:
  - title: "Create and place symbols"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/traces-mockups-symbols/create-and-place-symbols.html"
  - title: "Symbols panel options"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/traces-mockups-symbols/symbols-panel-options.html"
  - title: "Edit symbols"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/traces-mockups-symbols/edit-symbols.html"
---

# Dynamic Symbols: instance overrides and shared geometry

An instance can move, rotate or scale as a unit. Dynamic symbols also let you target individual components for appearance changes.

1. **Define a symbol.** Drag selected vector paths to `Window > Symbols` (**Shift+Cmd+F11**, Windows **Shift+Ctrl+F11**). In **Symbol Options**, choose **Dynamic Symbol** and name it.
2. **Place.** Drag the thumbnail onto the artboard for each linked instance. Use **Selection (V)** to transform the whole instance.

![Use one definition three times · Two paths in the master · Three linked instances](./assets/setup.svg)

3. **Override.** Deselect, then click a component with **Direct Selection (A)** and change its fill or stroke. Other instances keep their colors.
4. **Edit the definition.** Double-click the panel thumbnail, reshape a shared path and press **Esc**. Geometry updates across instances. Local color overrides stay on corresponding components.
5. **Detach.** Select one instance and click **Break Link to Symbol** for independent path edits. That copy stops receiving definition changes.

![Separate local and shared edits · Override the disk fills · Lengthen all tips in the master](./assets/result.svg)
