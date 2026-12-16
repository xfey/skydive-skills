---
name: figma-component-slots
title: "Slot properties and instance content limits"
description: "Convert nested frames into slots and configure preferred instances, sizing and layer-count guidance."
app: figma
app_name: "Figma"
app_version: "2026+"
category: design
lang: en
os: [macos, windows]
tags: [slots, component properties, preferred instances, slot limits]
sources:
  - title: "Create and use slots to build flexible components in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/38231200344599-Create-and-use-slots-to-build-flexible-components-in-Figma-Design"
  - title: "Migrate a library to using slots"
    url: "https://help.figma.com/hc/en-us/articles/38607529833751-Migrate-a-library-to-using-slots"
---

# Slot properties and instance content limits

A slot is an editable region within a component instance. Layers outside it remain part of the parent structure.

- Select a nested frame inside a main component. To create the parent first, use **Option+Cmd+K** (Windows **Ctrl+Alt+K**) or find **Create component** in Quick Actions **Cmd+K** (Windows **Ctrl+K**).

- Right-click **Convert to slot** or press **Cmd+Shift+S** (Windows **Ctrl+Shift+S**). Choose an existing slot property or create one. The component root cannot be a slot.

- In **Properties → Edit slot property** set **Minimum layers**, **Maximum layers** and **Select preferred instances**. **Only allow preferred instances** flags other content.

![Instances share the outer structure while their slots contain different layer counts](./assets/component-slots.svg)

- Use **Hug contents** on the growth axis. Enable **Set items to fill container by default** if inserted layers should stretch across the slot.

- On an instance, select the slot and click **Add instances** or drag layers into it. Open **Limits** to see warnings. Exceeding the layer count does not block editing.
