---
name: affinity-photo-curves-levels
title: "曲线、色阶与通道端点"
description: "设置剪切阈值与输出范围，并从图像采样定位曲线节点。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["拾取器", "LAB", "色阶", "曲线", "Alpha"]
sources:
  - title: "Affinity Photo 2 · 曲线调整"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Adjustments/adjustment_curves.html"
  - title: "Affinity Photo 2 · 色阶调整"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Adjustments/adjustment_levels.html"
  - title: "Affinity Photo 2 · 键盘快捷方式"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 曲线、色阶与通道端点

设置剪切阈值与输出范围，并从图像采样定位曲线节点。

1. 在 Photo 角色中按 **⌘L**（**Ctrl+L**）打开 **色阶**。按住 **⌥**（**Alt**）拖动 **黑阶** 或 **白阶** 预览剪切。用 **Gamma** 调中间色调。

2. 提高 **输出黑色色阶** 可抬高最暗输出，降低 **输出白色色阶** 可限制高亮。让输入黑白端点交叉可反转明暗。

![曲线、色阶与通道端点 · 色阶 · 曲线 · Alpha](./assets/controls.svg)

3. 按 **⌘M**（**Ctrl+M**）打开 **曲线**。选 **主要**、RGB、LAB 或 CMYK 的单个分量，或用 **Alpha** 调不透明度。调整所用模型可与文档不同。

4. 启用 **拾取器**，在 RGB 图像上向上拖动提亮采样色调。压低阴影节点并抬高高亮节点形成 S 曲线。显影角色的曲线不提供模型选择、Alpha 和拾取器。
