---
name: unity-inspector-expressions
title: "检视面板数值表达式与多选线性分布"
description: "在数值字段中为不同值批量加偏移，等距分配坐标或逐对象随机取值。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["场景编辑", "Inspector", "Numeric Fields", "Multi-edit", "Linear Ramp"]
sources:
  - title: "Unity 6 · Use numeric field expressions"
    url: "https://docs.unity3d.com/cn/current/Manual/InspectorNumericFields.html"
  - title: "Unity 6 · Inspect items"
    url: "https://docs.unity3d.com/cn/current/Manual/InspectorItems.html"
---

# 检视面板数值表达式与多选线性分布

**Hierarchy → multi-select → Inspector → Transform → Position**

在数值字段中为不同值批量加偏移，等距分配坐标或逐对象随机取值。

- 用 **⌘**（Ctrl）加单击选择分散对象，按 Shift 单击选择连续范围。共有数值框中的横线表示取值不同。

- 在 Rotation Y 中输入 `360/8` 等算式，按 **Return**（Enter）或移出焦点，所有选中项都变成计算结果。

- 要保留差异，在 Position X 输入 `+=2`，每个对象沿父级 X 轴移动两单位。输入 `*=0.5` 可将各自原值减半。

![+=2 保持原间距 · L(−4,4) 等距分布 · R(−4,4) 随机取值](./assets/controls.svg)

- 五个对象输入 `L(-4,4)` 依次得到 −4、−2、0、2、4，两端均包含。共用父级时便于比较局部坐标。

- 用 `R(-4,4)` 为各对象分别取随机值，重新输入可再次采样。按 **⌘Z**（Ctrl+Z）恢复上一组。

- 多选对象使用缩放表达式前先关闭 **Constrain Proportions**。有范围限制的字段可能钳制计算结果。
