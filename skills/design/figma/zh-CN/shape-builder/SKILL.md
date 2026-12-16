---
name: figma-shape-builder
title: "形状生成器的区域提取、减去与合并"
description: "通过单击、修饰键单击及拖动，分别处理相交路径形成的区域。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [形状生成器, 提取区域, 矢量编辑]
sources:
  - title: "Create custom shapes with the shape builder tool"
    url: "https://help.figma.com/hc/en-us/articles/31616004109847-Create-custom-shapes-with-the-shape-builder-tool"
  - title: "Edit vector layers"
    url: "https://help.figma.com/hc/en-us/articles/360039957634-Edit-vector-layers"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 形状生成器的区域提取、减去与合并

**Shape builder** 直接修改源路径。若需要保留原始轮廓，先用 **Cmd+D**（Windows **Ctrl+D**）复制。

- 需要用描边的实际宽度划分区域时，先用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Outline stroke** 将其转为轮廓。选相交的矢量图层，按 **Enter** 进入矢量编辑，在次级工具栏选 **Shape builder**。

- 悬停预览交点划出的区域。需要参与划分边界的图层都要纳入最初的选区。

- 单击区域，即可将它**提取**为独立图层。退出矢量编辑后可单独移动。

![单击提取交集，按修饰键点击减去，拖过区域合并](./assets/shape-builder.svg)

- 按住 **Option**（Windows **Alt**）点击高亮区域，只**减去**该区域。

- 连续拖过相邻区域，松手后经过的区域会**合并**，内部边界消失。
