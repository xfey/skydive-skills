---
name: unity-lightmap-filtering
title: "光照贴图采样、过滤与曝光预览"
description: "先判断直接光、间接光与环境光遮蔽的噪点来源，再平滑烘焙结果。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["光照烘焙", "Lightmaps", "Filtering", "Denoiser", "Exposure"]
sources:
  - title: "Unity 6 · 光照设置资源中光照贴图设置参考"
    url: "https://docs.unity3d.com/cn/current/Manual/Lightmaps-reference.html"
  - title: "Unity 6 · 光照窗口参考"
    url: "https://docs.unity3d.com/cn/current/Manual/lighting-window.html"
---

# 光照贴图采样、过滤与曝光预览

**Lighting → Scene → Lightmapping Settings → Filtering**

先判断直接光、间接光与环境光遮蔽的噪点来源，再平滑烘焙结果。

- 通过 **Window → Rendering → Lighting** 找到场景光照设置资源。多次烘焙时对比同一图集区域。

- 半影噪点增加 **Direct Samples**，反弹光斑驳增加 **Indirect Samples**，天空光噪点增加 **Environment Samples**。

- **None** 查看原始收敛结果，**Auto** 自动过滤。**Advanced** 分别控制直接光、间接光与环境光遮蔽。

![None 原始噪点 · Filter 平滑信号 · Exposure 仅预览](./assets/controls.svg)

- 选择硬件支持的 **Denoiser**。增大高斯半径会平滑细碎阴影，À-Trous 过滤有助保留边界。

- 在 **Baked Lightmaps** 双击图集打开预览，提高 **Exposure** 检查暗部纹素。显示曝光不改写烘焙值。

- 增加采样后接缝仍固定时检查 UV 重叠和图表间距。加大模糊可能扩散相邻图表的颜色。
