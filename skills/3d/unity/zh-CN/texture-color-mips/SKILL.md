---
name: unity-texture-color-mips
title: "纹理色彩空间、透明通道与多级渐远纹理"
description: "保留线性遮罩数值，减少透明边缘杂色并控制远处采样。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资源管理", "Texture Importer", "sRGB", "Mipmaps", "Alpha"]
sources:
  - title: "Unity 6 · 默认纹理导入设置窗口参考"
    url: "https://docs.unity3d.com/cn/current/Manual/texture-type-default.html"
  - title: "Unity 6 · Mipmaps"
    url: "https://docs.unity3d.com/cn/current/Manual/texture-mipmaps-introduction.html"
---

# 纹理色彩空间、透明通道与多级渐远纹理

**Project → Texture → Inspector → Texture Type → Default**

保留线性遮罩数值，减少透明边缘杂色并控制远处采样。

- 普通颜色图开启 **sRGB (Color Texture)**。线性项目会将采样 RGB 解码到线性空间。

- 打包金属度、粗糙度或遮挡数据时关闭 sRGB。否则存储的 0.5 在线性空间约为 0.214。

- 切线法线选 **Normal map**。Default 下用 **Alpha Source → Input Texture Alpha** 保留独立于 RGB 解码的透明度。

![sRGB 颜色解码 · Linear 数值保持 · Mipmaps 尺寸逐级减半](./assets/controls.svg)

- **Alpha Is Transparency** 将边缘颜色扩展至透明纹素，减少滤波杂边。透明区域 RGB 有数据时应关闭。

- **Generate Mipmaps** 每级宽高减半。完整方形链增加约三分之一存储量，可减轻远处闪烁。

- **Trilinear** 混合相邻级别。支持时提高 **Aniso Level** 改善斜视效果。单击 **Apply** 更新预览。
