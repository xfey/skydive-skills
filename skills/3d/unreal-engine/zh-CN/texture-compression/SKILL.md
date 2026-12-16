---
name: unreal-engine-texture-compression
title: "纹理色彩空间、压缩与Mip生成"
description: "保留线性数据，通过纹理构建设置控制远处细节。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["材质", "sRGB", "BC7", "DXT5", "Normalmap", "Mip Gen Settings"]
sources:
  - title: "Epic Games · 虚幻引擎中的纹理资产编辑器"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/texture-asset-editor-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的纹理格式支持和设置"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/texture-format-support-and-settings-in-unreal-engine?application_version=5.6"
---

# 纹理色彩空间、压缩与Mip生成

**纹理编辑器 → 细节 → 压缩与纹理**

保留线性数据，通过纹理构建设置控制远处细节。

- 显示编码的底色开启 **sRGB**。粗糙度、金属感、ORM遮罩及法线贴图关闭此项，按线性数据采样。

- 桌面BC目标上，**默认**通常无Alpha用DXT1，有Alpha用DXT5。**无Alpha压缩**会丢弃该通道。

- 打包数据选**遮罩**，支持的平台可用 **BC7** 提高颜色质量。单独查看各通道和压缩后大小。

![颜色 / sRGB · 遮罩 / 线性 · Mip / 逐级减细](./assets/controls.svg)

- 切线法线选**法线贴图**，桌面通常使用BC5。源贴图Y方向相反时启用**翻转绿色通道**。

- **Mip生成设置 → 来自纹理组**继承过滤设置。锐化前逐级预览Mip。正LOD偏差跳过精细层级，可减小烘焙体积。
