---
name: illustrator-map-packaging
title: "3D 和素材：图稿映射与表面定位"
description: "图形区域将图稿存为符号，可将单个或多个图形分别映射到 3D 表面。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [3D 和素材, 图稿映射, 表面, 图形]
sources:
  - title: "“3D 和素材”面板选项"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/special-effects-styles/create-3d-graphics/3d-materials-panel-options.html"
  - title: "将图稿映射到 3D 对象"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/special-effects-styles/create-3d-graphics/map-artwork-on-3d-objects.html"
  - title: "将图稿添加到 3D 面板"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/special-effects-styles/create-3d-graphics/add-artwork-to-the-3d-panel.html"
---

# 3D 和素材：图稿映射与表面定位

每个图形都有独立的表面位置。旋转 3D 对象会同时改变所有贴图的观察角度。

1. **显示目标表面**　选中 3D 对象，或选填色路径，在 `窗口 > 3D 和素材` 选**对象 > 凸出**。旋转对象，使目标面可见。
2. **添加图稿**　选中平面图稿，在**素材**中点**添加素材和图形 > 作为单个图形添加**。也可按住 **Option**（Windows **Alt**）把多个对象一起拖入面板，合成一个图形。

![3D 表面与图形来源 · 凸出路径 · 作为单个图形添加](./assets/setup.svg)

3. **拆分图形**　选**作为多个图形添加**可为每个对象生成独立缩略图，方便分别定位。图形作为符号保存在当前文档的 `窗口 > 符号` 中。
4. **映射**　重新选中 3D 对象，在**素材 > 图形**点缩略图。拖动蓝色构件沿表面移动图形，用手柄调整大小。
5. **控制跨面范围**　旋转对象查看贴图是否跨过棱边。缩小图形可限制在单面内，也可应用另一缩略图，单独定位第二个图形。

![图稿映射控件 · 拖动蓝色构件 · 缩放至单个表面以内](./assets/result.svg)
