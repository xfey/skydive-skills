---
name: affinity-photo-hdr-ocio-preview
title: "32 位 HDR 预览与 OpenColorIO 变换"
description: "区分显示曝光、视图变换与浮点图层堆叠中的颜色空间转换。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["OpenColorIO", "32 位预览", "HDR", "场景线性", "显示变换", "显示器"]
sources:
  - title: "Affinity Photo 2 · 使用 OpenColorIO"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/HDR/ocio.html"
  - title: "Affinity Photo 2 · 32 位预览"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Panels/32bitPanel.html"
  - title: "Affinity Photo 2 · OpenColorIO 调整"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Adjustments/adjustment_ocio.html"
---

# 32 位 HDR 预览与 OpenColorIO 变换

区分显示曝光、视图变换与浮点图层堆叠中的颜色空间转换。

1. 在 32 位 RGB 文档中打开 **窗口 > 32 位预览**。降低 **预览曝光** 查看高于显示白点的数值。**预览 Gamma** 同样只改变显示。

2. 在 **设置 > 颜色** 中选择 **OpenColorIO 配置文件**，设置资源所需的 **OpenColorIO 搜索文件夹**。重新启动 Photo 使配置生效。

![32 位 HDR 预览与 OpenColorIO 变换 · 场景线性 · 显示变换 · 显示器](./assets/controls.svg)

3. 在预览面板选择 **OCIO 显示变换**，按配置指定显示设备与视图。**ICC 显示变换** 使用基于配置文件的显示管理。

4. 要在文档内部变换，添加 **OCIO** 调整并指定 **源颜色空间** 与 **目标颜色空间**。临时切换工作空间时，在中间编辑层的上方添加反向变换。
