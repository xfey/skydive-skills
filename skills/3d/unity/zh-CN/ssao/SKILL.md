---
name: unity-ssao
title: "屏幕空间环境光遮蔽的输入、半径与采样成本"
description: "选择法线来源，平衡接触细节、分辨率、采样与模糊成本。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["渲染特效", "URP", "SSAO", "Depth Normals", "Downsample"]
sources:
  - title: "Unity 6 · 将屏幕空间环境遮避渲染器功能添加到 URP 渲染器"
    url: "https://docs.unity3d.com/cn/current/Manual/urp/add-ssao-renderer-feature-to-renderer.html"
  - title: "Unity 6 · 配置 URP 中的屏幕空间环境光遮蔽"
    url: "https://docs.unity3d.com/cn/current/Manual/urp/ssao-renderer-feature-reference.html"
---

# 屏幕空间环境光遮蔽的输入、半径与采样成本

**Universal Renderer Data → Add Renderer Feature → Screen Space Ambient Occlusion**

选择法线来源，平衡接触细节、分辨率、采样与模糊成本。

- 在当前渲染器中切换该功能，用固定机位比较效果。

- **Source → Depth Normals** 读取表面法线，可能需要预通道。**Depth** 依据 **Normal Quality** 从深度重建。

- 增大 **Radius** 可采样更远的邻域。屏幕覆盖范围越大开销越高，近镜头处尤其明显。

![Low 采样 4 次 · Medium 采样 8 次 · High 采样 12 次](./assets/controls.svg)

- **Intensity** 加强变暗程度。**Direct Lighting Strength** 控制遮蔽对直接光照的影响，零值保留直接光。

- **Samples** 低、中、高分别每像素采样 4、8、12 次。提高模糊前先比较细小角落。

- **Downsample** 将遮蔽计算的宽高各减半。在 Game 视图对比全分辨率下的细小轮廓。
