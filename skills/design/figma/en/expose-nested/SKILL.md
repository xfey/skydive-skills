---
name: figma-expose-nested
title: "Expose nested instance properties"
description: "Surface a child’s variant and text controls on the parent and coordinate them with Boolean visibility."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [nested instances, expose properties, Boolean, component properties]
sources:
  - title: "Explore component properties"
    url: "https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties"
  - title: "Edit instances with component properties"
    url: "https://help.figma.com/hc/en-us/articles/8883757553943-Edit-instances-with-component-properties"
  - title: "Figma高阶技能卡①丨90%设计师都忽略的组件四大属性！ | 人人都是产品经理"
    url: "https://www.woshipm.com/share/6158720.html"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Expose nested instance properties

Exposing a nested instance makes its existing properties available when the parent instance is selected.

- Define properties on the child’s main component or set first. Place an **instance** of that child inside the parent main component. Use Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Assets** to find the child by name and drag it into the parent.

- Select the parent main component or set. Open **Properties → + → Expose properties from → Nested instances**. If unavailable, check that a nested instance has component properties.

- In **Expose nested instances**, check the children to include. Select a parent instance to edit each child’s controls as a group.

![Variant and text properties of a child appear at the parent level](./assets/expose-nested.svg)

- For optional children, bind visibility through **Appearance → Apply variable/property** on the nested instance in the main component. A false Boolean hides the child and its exposed controls.

- To stop exposing a child, hover over its entry in the parent’s exposed list and click the remove icon. The nested instance remains in the component.
