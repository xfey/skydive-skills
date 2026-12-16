---
name: figma-button-properties
title: "Component properties and variant sets"
description: "Configure variant axes and bind text, layer visibility and nested instance swaps to independent controls."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [component properties, variants, Boolean, Instance swap, Text, design systems]
sources:
  - title: "Explore component properties"
    url: "https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties"
  - title: "Create and use variants"
    url: "https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants"
  - title: "Edit objects on the canvas in bulk"
    url: "https://help.figma.com/hc/en-us/articles/21635177948567-Edit-objects-on-the-canvas-in-bulk"
  - title: "Figma高阶技能卡①丨90%设计师都忽略的组件四大属性！ | 人人都是产品经理"
    url: "https://www.woshipm.com/share/6158720.html"
---

# Component properties and variant sets

Use **Variant** for distinct configurations. Text, Boolean and Instance swap properties can vary independently within each configuration.

- **Create component** — Select each source frame and press **Option+Cmd+K** (Windows **Ctrl+Alt+K**) or run the command in Quick Actions **Cmd+K** (Windows **Ctrl+K**). Select the resulting main components and click **Combine as variants**.

- In **Properties**, name each variant axis and give each variant a unique combination of values. Two sizes and two states yield four combinations. The top-left variant is the default.

![A Size by State matrix with one variant per combination](./assets/matrix.svg)

- **Properties → +** creates a property on the set. Choose its type, name and default, then **Create property**. Press **Q** on a nested layer to bind matching layers across variants.

- **Text** binds through **Text → Apply variable/property**. **Boolean** binds layer visibility in **Appearance → Apply variable/property**. Hidden Auto Layout children release their space.

- **Instance swap** binds via **Apply instance swap property** on a nested instance. Set **Preferred instances** to suggest replacements. Exit multi-edit with **Q** and edit the controls on an instance.

![Text, visibility and swap bindings map to distinct instance controls](./assets/bindings.svg)
