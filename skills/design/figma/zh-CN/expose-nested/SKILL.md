---
name: figma-expose-nested
title: "在父实例中显示嵌套实例属性（Expose properties）"
description: "在父级集中显示子实例的变体与文字控件，并与布尔显隐属性联动。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [嵌套实例, 暴露属性, 布尔属性, 组件属性]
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

# 在父实例中显示嵌套实例属性（Expose properties）

暴露嵌套实例后，选中父实例即可操作子实例已有的属性。

- 先在子组件的主组件或组件集上定义属性，再将它的 **实例** 放入父级主组件。用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Assets** 按名称查找子组件，将它拖入父组件。

- 选父级主组件或组件集，打开 **Properties → + → Expose properties from → Nested instances**。若缺少入口，确认内部实例已有组件属性。

- 在 **Expose nested instances** 勾选要暴露的子实例。选父实例后，可按子实例分组调整其属性。

![子实例的变体和文字属性在父实例上分组显示](./assets/expose-nested.svg)

- 可选子层在主组件里通过 **Appearance → Apply variable/property** 绑定显隐。布尔值为 false 时，子实例及其暴露的控件一起隐藏。

- 在父级暴露列表悬停对应条目，点移除图标即可取消暴露，组件中的嵌套实例仍保留。
