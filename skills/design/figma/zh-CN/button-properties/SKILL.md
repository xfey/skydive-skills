---
name: figma-button-properties
title: "组件属性与变体集（Text / Boolean / Instance swap）"
description: "定义变体维度，分别绑定文字、图层显隐与嵌套实例替换属性。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [组件属性, 变体, 布尔属性, 实例交换, 文本属性, 设计系统]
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

# 组件属性与变体集（Text / Boolean / Instance swap）

**Variant** 定义结构或状态组合。文字、布尔与实例交换属性可在同一组合内独立变化。

- 逐个选源画框，按 **Option+Cmd+K**（Windows **Ctrl+Alt+K**）或在快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜 **Create component**。多选主组件，点 **Combine as variants**。

- 在 **Properties** 命名各变体维度，每个变体的属性值组合应唯一。两种尺寸与两种状态共四种组合，左上角为默认变体。

![尺寸与状态组成矩阵，每个组合对应一个变体](./assets/matrix.svg)

- 在组件集 **Properties → +** 选属性类型，设置名称与默认值，点 **Create property**。选中嵌套层按 **Q** 可跨变体绑定匹配层。

- **Text** 在 **Text → Apply variable/property** 绑定。**Boolean** 在 **Appearance → Apply variable/property** 绑定显隐。自动布局中的隐藏子层不占位。

- **Instance swap** 通过嵌套实例的 **Apply instance swap property** 绑定。用 **Preferred instances** 推荐替换项。按 **Q** 退出多重编辑，在实例上调整属性。

![文字、显隐和替换分别映射到实例控件](./assets/bindings.svg)
