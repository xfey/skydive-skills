---
name: unity-progressive-lightmaps
title: "渐进 GPU 烘焙与纹素密度"
description: "按渲染器分配光照贴图面积，区分图集容量问题与采样噪点。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["光照烘焙", "Lighting Settings", "Progressive GPU", "Lightmap Resolution", "Texels"]
sources:
  - title: "Unity 6 · 光照设置资源中光照贴图设置参考"
    url: "https://docs.unity3d.com/cn/current/Manual/Lightmaps-reference.html"
  - title: "Unity 6 · 优化烘焙"
    url: "https://docs.unity3d.com/cn/current/Manual/GPUProgressiveLightmapper.html"
---

# 渐进 GPU 烘焙与纹素密度

**Window → Rendering → Lighting → Scene**

按渲染器分配光照贴图面积，区分图集容量问题与采样噪点。

- 创建或指定 **Lighting Settings** 资源。开启 **Baked Global Illumination**，在支持的设备选 **Lightmapper → Progressive GPU**。

- 静态几何体开启 **Mesh Renderer → Contribute Global Illumination**，将 **Receive Global Illumination** 设为 **Lightmaps**。

- **Lightmap Resolution** 表示每世界单位的纹素数。3 单位宽度在每单位 20 纹素时，打包前约占 60 纹素。

![10 texels × 3 30 纹素 · 20 texels × 3 60 纹素 · Area 约为四倍](./assets/controls.svg)

- **Scale In Lightmap** 乘以局部线密度。密度加倍，面积约为四倍。光照细节较少的表面可降低倍率。

- **Max Lightmap Size** 限制单张图集边长。大图集能减少张数，也可能增加峰值内存。显存不足时可先降密度。

- 执行 **Generate Lighting**，在 **Baked Lightmaps** 查看图集占用。增加采样可降低噪点，图表分辨率保持不变。
