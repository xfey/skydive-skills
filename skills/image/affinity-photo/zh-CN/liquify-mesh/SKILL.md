---
name: affinity-photo-liquify-mesh
title: "液化网格、冻结蒙版与重建"
description: "选择实时或直接变形，保护固定区域并复用已保存的网格。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["液化角色", "实时滤镜", "冻结", "液化前推", "重建网格"]
sources:
  - title: "Affinity Photo 2 · 使用液化角色进行环绕"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/LiquifyPersona/liquify.html"
  - title: "Affinity Photo 2 · 液化角色中的蒙版"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/LiquifyPersona/liquify_masking.html"
  - title: "Affinity Photo 2 · 网格面板"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/LiquifyPersona/liquify_panelMesh.html"
  - title: "Affinity Photo 2 · 液化"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Filters/filter_liquify.html"
---

# 液化网格、冻结蒙版与重建

选择实时或直接变形，保护固定区域并复用已保存的网格。

1. 可编辑变形用 **图层 > 新建实时滤镜图层 > 畸变 > 液化**，最后单击 **完成**。直接进入 **液化角色** 并单击 **应用** 会改变像素图层。

2. 用 **液化冻结工具** 涂出保护区，用 **液化解冻工具** 解除。**液化前推** 沿笔划移动网格。对支持反向操作的工具按 **⌥**（**Alt**）可反转效果。

![液化网格、冻结蒙版与重建 · 冻结 · 液化前推 · 重建网格](./assets/controls.svg)

3. 用 **液化重建** 涂过局部变形。全局控制使用 **网格 > 重建网格**。0% 移除变形，100% 保留原样，更高值放大变形。

4. **显示网格** 可观察位移。用 **保存网格** 和 **加载网格** 转移变形。**上一个网格** 调用上次会话，**重置网格** 清除当前位移。
