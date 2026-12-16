---
name: after-effects-camera-rack-focus
title: "摄像机景深：焦点距离、光圈与自动跟焦"
description: "在经典 3D 中设置焦平面，手动改变焦点距离或链接到运动图层。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["景深", "焦点距离", "光圈", "转焦"]
sources:
  - title: "After Effects 中的摄像机、光和目标点"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-layers/camera-layer/cameras-lights-points-interest.html"
  - title: "School of Motion • Working with Cameras in After Effects"
    url: "https://schoolofmotion.com/blog/cameras-after-effects"
---

# 摄像机景深：焦点距离、光圈与自动跟焦

**焦点距离** 沿光轴测量。摄像机未旋转且朝向 Z 轴正方向时，图层 Z 减去摄像机 Z 就是该平面的焦点距离。

1. 按 **Cmd+K**（Windows **Ctrl+K**）打开 **合成设置**，选 `3D 渲染器 > 经典 3D`。给不同深度的图层开启三维，例如两层 Z 分别为 **0、800**。

2. 选 `图层 > 新建 > 摄像机`。让摄像机和目标点的 X、Y 相同，摄像机 Z 设为 **−1200**，目标点 Z 为 **0**。

![焦点距离、1200 像素、1600 像素、2000 像素](./assets/diagram.svg)

3. 展开 **摄像机选项**，开启 **景深**。先用 **光圈 60 像素、模糊层次 100%**，在 **活动摄像机** 视图按完整分辨率预览。

4. 给 **焦点距离** 设两个相隔 12 帧的关键帧，数值为 **1200、2000**，选中后按 **F9**。两层都太清晰时加大光圈。

5. 若要持续跟焦，同时选摄像机与主体层，选 `图层 > 摄像机 > 将焦距链接到图层`。切回手动转焦前停用该表达式。

![近景清晰  /  远景清晰](./assets/preview.png)
