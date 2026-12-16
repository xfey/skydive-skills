---
name: unity-scene-navigation
title: "Scene 视图聚焦、环绕与飞越"
description: "指定环绕中心、跟随移动对象并调节飞越速度，保持场景摄像机的变换不变。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["场景编辑", "Scene View", "Flythrough", "Frame Selected"]
sources:
  - title: "Unity 6 · Scene 视图导航"
    url: "https://docs.unity3d.com/cn/current/Manual/SceneViewNavigation.html"
  - title: "Unity 6 · Scene 视图摄像机"
    url: "https://docs.unity3d.com/cn/current/Manual/SceneViewCamera.html"
---

# Scene 视图聚焦、环绕与飞越

**Window → General → Scene** · **F**

指定环绕中心、跟随移动对象并调节飞越速度，保持场景摄像机的变换不变。

- 在层级视图中选择对象，光标移入 Scene 后按 **F**（Edit → Frame Selected），同时重设环绕中心。

- 按 **Shift+F**（Lock View to Selected）跟随移动的轴心。改选其他对象并重新聚焦即可换目标。

- 按 **Q** 切到视图工具。中键拖移平移，**Option**（Alt）加左键拖移环绕，加右键拖移缩放。

![F 聚焦轴心 · Option (Alt) 绕轴心旋转 · RMB + WASD 飞越](./assets/controls.svg)

- 单击方向覆盖层的圆锥沿轴观察，单击中心立方体切换透视与正交。无法环绕时解除挂锁。

- 在透视模式下按住右键转动视角，**W/S** 前进后退，**A/D** 横移，**Q/E** 下降上升。

- 飞越时滚动滚轮调速，按住 **Shift** 临时加速。2D 模式下右键拖移为平移，无法飞越。
