---
name: unity-layout-sizing
title: "布局组、弹性尺寸与内容大小适配器"
description: "按顺序分配可用空间，解决矩形变换同轴多重驱动。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["界面与物理", "uGUI", "Layout Group", "Layout Element", "Content Size Fitter"]
sources:
  - title: "uGUI 2.0 · Horizontal Layout Group"
    url: "https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/script-HorizontalLayoutGroup.html"
  - title: "uGUI 2.0 · Content Size Fitter"
    url: "https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/script-ContentSizeFitter.html"
  - title: "uGUI 2.0 · Making UI elements fit the size of their content"
    url: "https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/HOWTO-UIFitContentSize.html"
---

# 布局组、弹性尺寸与内容大小适配器

**Inspector → Add Component → Layout → Horizontal Layout Group**

按顺序分配可用空间，解决矩形变换同轴多重驱动。

- 纵列可用 Vertical Layout Group。Padding 设置外围留白，Spacing 设置子项间距。

- 在管理轴启用 **Control Child Size**。子项的 **Layout Element** 可分别覆盖最小、首选和弹性尺寸。

- 布局组先分配最小值，再增长到首选值，剩余空间按弹性权重分配。

![Padding 预留边距 · Preferred 子项尺寸 · Flexible 余量一比二](./assets/controls.svg)

- 关闭 **Child Force Expand**，让零弹性项保持首选尺寸。权重 1 和 2 会把剩余 90 单位分成 30 和 60。

- 自适应高度的列在组容器上加 **Content Size Fitter**，将 **Vertical Fit** 设为 **Preferred Size**，水平轴不约束。

- 每轴保留一个尺寸驱动。父组控制宽度时，用 Layout Element 提供子项首选宽度，避免再用适配器驱动同轴。
