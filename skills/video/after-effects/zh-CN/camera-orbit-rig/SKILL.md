---
name: after-effects-camera-orbit-rig
title: "双节点摄像机：环绕支点与推拉距离"
description: "让三维空对象与目标点重合，分别控制环绕角度和摄像机距离。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["双节点摄像机", "环绕", "空对象", "视差"]
sources:
  - title: "After Effects 中的摄像机、光和目标点"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-layers/camera-layer/cameras-lights-points-interest.html"
  - title: "在 After Effects 中使用 3D 图层"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-layers/3d-layers/3d-layers.html"
  - title: "School of Motion • Working with Cameras in After Effects"
    url: "https://schoolofmotion.com/blog/cameras-after-effects"
  - title: "星美男 AE 公开课 • 34–36 摄像机"
    url: "https://www.lookae.com/xmn-ae/"
---

# 双节点摄像机：环绕支点与推拉距离

双节点摄像机始终朝向 **目标点**。将目标点处的三维空对象设为父级，可分别控制环绕旋转和径向移动。

1. 开启需受摄像机影响的图层的 **3D 图层** 开关。用合成坐标确定环绕中心。例如 1920 × 1080 画幅在 Z = 0 时的中心为 **960, 540, 0**。

2. 选 `图层 > 新建 > 摄像机`，设 **类型 > 双节点摄像机**。将 **目标点** 设为环绕中心。摄像机 **位置** 的 X、Y 先与目标点相同，Z 按所需半径偏移，例如 **−1800 像素**。

![顶视图 • 半径不变、−30°、0°、+30°](./assets/diagram.svg)

3. 按 **Shift+Option+Cmd+Y**（Windows **Shift+Alt+Ctrl+Y**）执行 `图层 > 新建 > 空对象`。开启三维，锚点保持零值，**位置** 设为同一个环绕中心。

4. 从摄像机的 **父级和链接** 列直接拖动关联器到空对象，不按 Shift。选空对象按 **R**，用 **Y 轴旋转** 水平环绕，**X 轴旋转** 垂直环绕。**−30° 到 +30°** 对应 60° 圆弧。

5. 用 **2 个视图** 同看 **顶部** 和 **活动摄像机**。改变摄像机局部 Z 可推拉镜头。要保持支点固定，检查局部 **目标点** 是否始终为 **0, 0, 0**。
