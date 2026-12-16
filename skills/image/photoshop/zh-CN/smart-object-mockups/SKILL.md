---
name: photoshop-smart-object-mockups
title: "智能对象样机的共享副本、独立换稿与变形"
description: "控制副本是否同步更新，替换内容时保留扭曲或圆柱体变形。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [智能对象, 样机, 扭曲, 圆柱体, 包装设计]
sources:
  - title: "在 Photoshop 中编辑 Smart Object 内容 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/smart-objects/edit-the-contents-of-a-smart-object.html"
  - title: "在 Photoshop 中复制智能对象 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/smart-objects/duplicate-an-embedded-smart-object.html"
  - title: "在 Photoshop 中使用圆柱体变形工具变形图层 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/effects-filters/artistic-stylize-filters/warp-a-layer-wth-cylindrical-transform.html"
  - title: "食品包装，用PS制作一个简单的食品包装样机 - 广告包装 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2017/145557.html"
---

# 智能对象样机的共享副本、独立换稿与变形

智能对象把源像素与外层的变换、蒙版和滤镜分开保存。替换时保持源画布尺寸一致，定位更准确。

1. 选 `文件 > 置入嵌入对象` 把源文件存入文档，或用 `文件 > 置入链接对象` 引用外部文件。贴合平面时按 **Cmd+T**（Windows **Ctrl+T**），右键选 **扭曲**，单独调整四角。
2. 曲面选 `编辑 > 变换 > 变形`，预设选 **圆柱体**。上方中点控制两条弧，下方中点只改底弧，横移中心可调整透视。
3. 在主文档里设置遮挡蒙版和光影调整，换稿时这些效果独立保留。

![平面内页，原稿 PSD，扭曲，圆柱体](./assets/diagram.svg)

4. 对嵌入对象按 **Cmd+J**（Windows **Ctrl+J**）会生成共用源稿的副本。选 `图层 > 智能对象 > 通过拷贝新建智能对象` 可生成独立源稿。
5. 双击缩略图编辑，按 **Cmd+S**（Windows **Ctrl+S**）更新所有共享实例。用 `图层 > 智能对象 > 替换内容` 可直接换入另一个文件。

![更新范围，复制图层，通过拷贝新建，外层蒙版](./assets/settings.svg)
