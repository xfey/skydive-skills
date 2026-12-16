---
name: unity-texture-platforms
title: "平台纹理覆盖、ASTC 块、BC7 与 Crunch"
description: "区分显存块预算与下载压缩，按平台选择纹理尺寸。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资源管理", "Texture Importer", "Compression", "ASTC", "BC7", "Crunch"]
sources:
  - title: "Unity 6 · 内存中的纹理格式"
    url: "https://docs.unity3d.com/cn/current/Manual/texture-compression-formats.html"
  - title: "Unity 6 · 按平台选择 GPU 纹理格式"
    url: "https://docs.unity3d.com/cn/current/Manual/texture-choose-format-by-platform.html"
---

# 平台纹理覆盖、ASTC 块、BC7 与 Crunch

**Project → Texture → Inspector → platform tab**

区分显存块预算与下载压缩，按平台选择纹理尺寸。

- 先设 Default 基线，再选目标平台图标，勾选 **Override for** 解锁独立设置。

- 先调整 **Max Size**。每像素位数不变时，宽高各减半，顶层纹素数降至四分之一。

- **Format → Automatic** 依平台和透明度需求选格式。支持 BC7 的桌面平台每 4×4 块用 128 位，即每像素 8 位。

![BC7 · 4×4 每像素 8 位 · ASTC · 6×6 每像素 3.56 位 · ASTC · 8×8 每像素 2 位](./assets/controls.svg)

- 支持 ASTC 的移动设备每块用 128 位。**6×6** 平均每像素 3.56 位，**8×8** 为 2 位，细节更少。

- 适用的 DXT 或 ETC 格式可开 **Use Crunch Compression**。它缩减存储数据，加载时还原为底层 GPU 格式。

- 提高压缩质量可减少伪影，导入更耗时。**Apply** 后对比平台预览，设备不支持的格式可能在运行时展开。
