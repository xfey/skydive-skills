---
name: affinity-designer-pixel-textures
title: "在矢量形状内绘制像素纹理"
description: "在独立栅格图层绘制，用实时矢量轮廓限定纹理范围。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["矢量边界", "像素图层", "剪切纹理", "绘图画笔工具"]
sources:
  - title: "Affinity Designer 2 · 图层剪切"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Layers/layerClip.html"
  - title: "Affinity Designer 2 · 绘图像素画笔笔划"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Painting/pixel_painting.html"
  - title: "Affinity Designer 2 · 绘图画笔工具"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Tools/tools_paintBrush.html"
  - title: "Affinity Designer 2 · 键盘快捷方式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 在矢量形状内绘制像素纹理

在独立栅格图层绘制，用实时矢量轮廓限定纹理范围。

1. 切换到**像素角色**，按 **⌘⇧N**（**Ctrl+Shift+N**）新建像素图层。在**图层**面板中把它拖到矢量形状的名称上，选中缩进的像素子项。

2. 用**绘图画笔工具 (B)** 在**画笔**面板选择纹理。**宽度**以像素指定笔触大小，降低**流量**可逐渐堆积颜色，降低**硬度**可柔化边缘。

![在矢量形状内绘制像素纹理 · 矢量边界 · 像素图层 · 剪切纹理](./assets/controls.svg)

3. 在空白图层落笔时关闭**保护 Alpha**。要仅重绘已有笔迹时再开启。子项的不透明度和混合模式可独立于父级填充调整。

4. 返回 **Designer 角色 > 节点工具 (A)** 修改父级轮廓，显示或隐藏局部纹理。若只需移动轮廓内的纹理，单独选中像素子项并用 **V** 拖动。
