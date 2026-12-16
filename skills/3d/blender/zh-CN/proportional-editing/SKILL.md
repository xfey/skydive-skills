---
name: blender-proportional-editing
title: "衰减编辑的半径、衰减曲线与连通限制"
description: "用距离函数与网格连通性控制变换对未选元素的影响。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["衰减编辑", "仅相连项", "衰减", "从视角投影"]
sources:
  - title: "Blender 4.5 · 衰减编辑"
    url: "https://docs.blender.org/manual/zh-hans/4.5/editors/3dview/controls/proportional_editing.html"
---

# 衰减编辑的半径、衰减曲线与连通限制

物体模式影响附近的整个物体，编辑模式影响附近的网格元素。选中项始终接受完整变换。

- 在 3D 视图按 **O** 或点击顶栏同心圆。开始 **G、R、S** 后滚动调整半径，也可用 **PageUp / PageDown**。

- 用 **Shift+O** 或衰减菜单选择曲线。圈内令 `d = 距离 / 半径`，**线性** 权重为 `1 − d`，**锐利** 为 `(1 − d)²`。

- **平滑** 在两端缓入缓出，**球状** 在靠近边缘时仍保留较大影响，**根凸** 取线性权重的平方根。**常值** 在半径内等幅变化，**随机** 逐元素改变权重。

![权重随归一化距离的变化](./assets/controls.svg)

- 网格编辑模式按 **Option+O**（Windows **Alt+O**）切换 **仅相连项**，沿连通网格计算距离，断开的部分不受影响。

- 关闭仅相连项后可用 **从视角投影**。计算距离时忽略视线深度，选区正后方被遮挡的顶点也可能移动。
