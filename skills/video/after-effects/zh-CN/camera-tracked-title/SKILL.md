---
name: after-effects-camera-tracked-title
title: "用 3D 摄像机跟踪器把文字贴到实拍墙面"
description: "解算摄像机运动，用墙面跟踪点确定平面，再把三维文字吸附到跟踪空对象。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: [3D 摄像机跟踪器, 摄像机反求, 空对象, 父级和链接, 文字合成]
sources:
  - title: "在 After Effects 中跟踪 3D 摄像机运动"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-3d-composition/3d-camera-tracker-effect/tracking-3d-camera-movement.html"
  - title: "在 After Effects 中调整图层属性"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-layers/layer-properties/layer-properties.html"
---

# 用 3D 摄像机跟踪器把文字贴到实拍墙面

选择有视差的连续镜头。摄像机横移时，近景和远景错开的幅度有助于解算深度。固定机位摇摄提供的深度信息较少。

1. 选中尺寸与合成一致、未做变换的素材，在 `窗口 > 跟踪器` 中点 **跟踪摄像机**。分析和解算结束后，在 **效果控件** 中选中 **3D 摄像机跟踪器**，显示跟踪点。
2. 删除跟着行人或车辆移动的点。等解算更新，在同一面墙上找三个间距较大的点，将指针悬停在三点之间。观察红色靶心的倾角，把中心拖到文字落点。

![同一墙面的三个点确定目标平面，排除移动物体上的点](./assets/plane.svg)

3. 按住 **Control 单击** 靶心（Windows **右击**），选 **创建空白和摄像机**。当前解算已有摄像机时选 **创建空白**。将空对象改名为 **墙面**。
4. 打开文字层的 **3D 图层** 立方体开关。按住 **Shift**，从文字层的 **父级和链接** 列拖动关联器到墙面，让子层吸附到父级。摄像机保持独立。
5. 在 **活动摄像机** 视图调文字的 **缩放（S）** 和局部 **位置（P）**。贴墙时局部 Z 保持 **0**。若镜头末尾文字滑动，检查三点中是否混入突出墙面的装饰条。

![摄像机独立取景，三维文字跟随墙面空对象](./assets/parent.svg)
