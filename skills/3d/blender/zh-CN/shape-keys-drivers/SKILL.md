---
name: blender-shape-keys-drivers
title: "相对形态键、形变遮罩与旋转驱动"
description: "按参照形态混合顶点位移，在指定关节角度范围驱动校正形态键。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["形态键", "形变目标", "相对", "驱动器"]
sources:
  - title: "Blender 4.5 · 形态键面板"
    url: "https://docs.blender.org/manual/zh-hans/4.5/animation/shape_keys/shape_keys_panel.html"
  - title: "Blender 4.5 · 工作流程"
    url: "https://docs.blender.org/manual/zh-hans/4.5/animation/shape_keys/workflow.html"
  - title: "Blender 4.5 · 驱动器面板"
    url: "https://docs.blender.org/manual/zh-hans/4.5/animation/drivers/drivers_panel.html"
---

# 相对形态键、形变遮罩与旋转驱动

相对形态键使用一致的顶点顺序。各键与参照形态的差值按权重相加，再进行骨架形变。

- 物体模式选网格，在 **物体数据属性 → 形态键** 点 **+** 建立基型，再点 **+** 新建形态键。开启 **相对**。

- 选新键按 **Tab** 编辑顶点位置。回物体模式设 **值 0.5**，此时只施加相对参照形态的一半位移。参照项由 **相对于** 指定。

- 指定 **顶点组** 可逐点乘以权重。**混合后的新形态** 记录当前混合结果。将新键调至 1 前先归零原滑块，避免重复叠加。

![关节角度与形态权重](./assets/controls.svg)

- 悬停值按 **Ctrl+D**。将 **变换通道** 变量 `r` 指向骨架、姿态骨骼、旋转轴及 **局部空间**。正向 0…90° 用 `min(max(r / (pi/2), 0), 1)`。

- 按时间顺序过渡时关闭 **相对**，改给 **估算时刻** 插帧。绝对形态键用同一时间值在序列间插值。
