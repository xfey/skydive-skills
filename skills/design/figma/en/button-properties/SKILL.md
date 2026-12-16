---
name: figma-button-properties
title: "Button variants with text, visibility and icon swaps"
description: "Build a four-variant button and expose its label, optional icon and preferred replacements on the instance."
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

# Button variants with text, visibility and icon swaps

Use variants for size and state. One nested icon can handle both visibility and replacement, keeping the set at four variants.

1. Make a horizontal Auto Layout button with an **Add** icon instance and a **Label** text layer, gap **8**, width **Hug contents**. Duplicate the frame with **Cmd+D** (Windows **Ctrl+D**) until there are four.
2. Set heights **32** and **40** for S and M. Give each size a normal and a muted fill. Name the frames `Button/S/Default`, `Button/S/Disabled`, `Button/M/Default`, `Button/M/Disabled`.
3. Convert each frame separately with **Option+Cmd+K** (Windows **Ctrl+Alt+K**). Quick Actions **Cmd+K** (Windows **Ctrl+K**) also finds `Create component`. Select all four main components and click `Combine as variants`. In `Properties` rename the two slash-derived properties **Size** and **State**.

![Four unique Size and State pairs with the default in the upper left](./assets/matrix.svg)

4. On the set use `Properties > +` to create **Text** named **Label** (Add), **Boolean** named **Show icon** (true) and **Instance swap** named **Icon** (Add). Under `Preferred instances` include Add and Check. Confirm each with `Create property`.
5. Select one nested text layer and press **Q** to multi-edit its matches. Hover over the `Text` field, choose `Apply variable/property > Label`, then exit with **Q**.
6. Select the nested icon and press **Q**. Bind `Appearance > Apply variable/property > Show icon` and `Apply instance swap property > Icon` at the top of the sidebar. Exit with **Q**. Drag an instance from `Assets` and toggle **Show icon** off to collapse the gap.

![Three instance controls mapped to the text and icon layers](./assets/bindings.svg)
