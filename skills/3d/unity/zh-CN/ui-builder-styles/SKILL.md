---
name: unity-ui-builder-styles
title: "UI Builder 层级、UXML 与可复用 USS 类"
description: "分离文档结构与共享样式，排查类选择器被内联值覆盖的问题。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["界面与物理", "UI Toolkit", "UI Builder", "UXML", "USS"]
sources:
  - title: "Unity 6 · UI Builder 入门"
    url: "https://docs.unity3d.com/cn/current/Manual/UIB-getting-started.html"
  - title: "Unity 6 · 使用 UI Builder 设置 UI 样式"
    url: "https://docs.unity3d.com/cn/current/Manual/UIB-styling-ui-using-uss-selectors.html"
---

# UI Builder 层级、UXML 与可复用 USS 类

**Window → UI Toolkit → UI Builder**

分离文档结构与共享样式，排查类选择器被内联值覆盖的问题。

- 新建文档并存为 **UXML**。从 Library 拖 VisualElement 到 Hierarchy，再把控件嵌入其下。

- 在 Inspector 为单个元素命名，通过 **#名称** 选择。**.类名** 可匹配多个元素。

- 在 **StyleSheets → +** 创建或附加 USS 文件。新增 **.toolbar** 等选择器，拖到对应元素上。

![UXML 元素树 · USS 类规则 · UI Document 面板绑定](./assets/controls.svg)

- 选中选择器本身再修改背景、间距或文字样式即可共享。直接改元素会生成内联样式。

- 某个元素未跟随类样式时，右键内联属性选 **Unset**。调整样式表次序前检查更高优先级的选择器。

- 保存文档。运行时显示需在 **UI Document → Source Asset** 指定文档并配置 **Panel Settings**。在 Builder 预览模式可测试控件状态。
