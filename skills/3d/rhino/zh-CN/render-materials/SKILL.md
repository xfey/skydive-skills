---
name: rhino-render-materials
title: "物理基础材质、环境与渲染"
description: "按图层或物件赋予材质，用环境设置控制反射与照明。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Materials", "Environments", "Render", "BatchRenderNamedViews", "物理基础材质", "粗糙度", "环境"]
sources:
  - title: "McNeel · Rhino 8 · Materials"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/materials.htm"
  - title: "McNeel · Rhino 8 · Environments"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/environments.htm"
  - title: "McNeel · Rhino 8 · Render"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/render.htm"
  - title: "McNeel · Rhino 8 · NamedView"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/namedview.htm"
---

# 物理基础材质、环境与渲染

打开**材质** `_Materials`，选择**添加材质 → 物理基础材质**。切到渲染模式查看赋予结果。

- 右击材质用**赋予给图层**，或拖到指定物件。按图层取材质的物件会随图层更新，单独赋予的材质则覆盖图层来源。

- **基础颜色**决定底色，**金属**改变反射模型，**粗糙度**扩大反射角范围。粗糙度 0% 时反射清晰。用贴图控制各处差异。

![物理基础材质、环境与渲染 · 低粗糙度 / 高粗糙度 / 环境](./assets/controls.svg)

- 在**环境** `_Environments` 建立**基本环境**，载入背景图片并匹配投影方式。经纬全景图选**球面矩形**。旋转改变高光方向，强度控制亮度。

- 在渲染设置中指定背景、天光或反射环境。用**渲染 → Render** `_Render` 渲染当前视图，或用**批量渲染已命名视图** `_BatchRenderNamedViews` 处理保存的视角。
