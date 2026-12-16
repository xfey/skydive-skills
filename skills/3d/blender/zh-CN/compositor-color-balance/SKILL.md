---
name: blender-compositor-color-balance
title: "色彩平衡的分区色轮、ASC-CDL 与白点"
description: "选择调色模型，用灰度系数控制校正范围。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["色彩平衡", "提升", "伽玛", "增益", "白点", "ASC-CDL"]
sources:
  - title: "Blender 4.5 · 色彩平衡节点"
    url: "https://docs.blender.org/manual/zh-hans/4.5/compositing/types/color/adjust/color_balance.html"
  - title: "Blender 5.0 · 色彩平衡节点"
    url: "https://docs.blender.org/manual/zh-hans/5.0/compositing/types/color/adjust/color_balance.html"
  - title: "Blender 4.5 · 色彩管理"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/color_management.html"
---

# 色彩平衡的分区色轮、ASC-CDL 与白点

色彩平衡在显示变换前改变图像值。比较校正结果时保持查看变换一致。

- 合成器按 **Shift+A** 搜 **色彩平衡**。把 **渲染层 → 图像** 接入颜色输入，输出接 **预览器**。

- **提升** 主要影响阴影，**伽玛** 调中间调，**增益** 调高亮，作用范围会重叠。色轮向某颜色拖动会添加该色，向补色拖动可抵消偏色。

- 用 **偏移/能量/斜率 (ASC-CDL)** 时从偏移 0、能量 1、斜率 1 开始。基值为零且数值为正时，各通道按 `(输入 × 斜率 + 偏移)^能量` 计算。

![色轮主要影响区域](./assets/controls.svg)

- 选 **白点** 时，输入色温和色调描述原照明，输出指定目标白点。两组相同则不产生白点偏移。

- 遮罩接系数，黑色保留输入，白色完整应用校正。结果在 4.5 接 **合成**，5.0 接 **组输出**。
