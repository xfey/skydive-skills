---
name: figma-component-slots
title: "插槽属性与实例内容限制（Slot）"
description: "把嵌套画框转为插槽，配置首选实例、尺寸规则与图层数量提示。"
app: figma
app_name: "Figma"
app_version: "2026+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [插槽, 组件属性, 首选实例, 插槽限制]
sources:
  - title: "Create and use slots to build flexible components in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/38231200344599-Create-and-use-slots-to-build-flexible-components-in-Figma-Design"
  - title: "Migrate a library to using slots"
    url: "https://help.figma.com/hc/en-us/articles/38607529833751-Migrate-a-library-to-using-slots"
---

# 插槽属性与实例内容限制（Slot）

插槽是组件实例中可自由增减内容的区域，外部结构仍由主组件维护。

- 选主组件中的嵌套画框。若需先建立主组件，选父框按 **Option+Cmd+K**（Windows **Ctrl+Alt+K**）或在快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜 **Create component**。

- 右击选 **Convert to slot** 或按 **Cmd+Shift+S**（Windows **Ctrl+Shift+S**）。可绑定已有插槽属性或新建。组件根层无法作为插槽。

- 在 **Properties → Edit slot property** 设置 **Minimum layers**、**Maximum layers**，用 **Select preferred instances** 配置推荐项。开启 **Only allow preferred instances** 会标记非推荐内容。

![外层结构一致的实例可容纳不同数量的插槽子层](./assets/component-slots.svg)

- 插槽沿增长方向用 **Hug contents**。若新增子层需默认填满插槽，开启 **Set items to fill container by default**。

- 选中实例内的插槽，点 **Add instances** 或拖入图层。打开 **Limits** 查看提醒，超过数量限制仍能编辑。
