---
name: photoshop-layer-comps-variants
title: "图层复合的状态记录、更新与文件导出"
description: "在 PSD 中记录图层可见性、位置与外观，将各图层复合导出为独立文件。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [图层复合, 多方案, 可见性, 导出]
sources:
  - title: "在桌面版 Adobe Photoshop 中创建和管理图层复合 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/create-layer-compositions/create-and-manage-layer-comps.html"
  - title: "在 Photoshop 中复制智能对象 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/smart-objects/duplicate-an-embedded-smart-object.html"
---

# 图层复合的状态记录、更新与文件导出

图层复合记录已有图层的指定属性。文字内容和像素修改会影响所有复合。要切换内容，可分层保存并记录可见性。

1. 打开 `窗口 > 图层复合`，设置当前图层状态，点 **创建新的图层复合** 并命名。
2. 记录 **可见性、位置、外观（图层样式）**。内嵌 PSD 也有复合时，同时记录 **智能对象的图层复合选择**。
3. 修改要记录的属性，再建一个复合。点复合名称左侧方框应用状态。未记录的属性保留当前值。

![保存的状态，浅色版，深色版，共用标志](./assets/diagram.svg)

4. 修改已有复合时先应用它，再编辑图层并点 **更新图层复合**。出现警告图标时检查引用的图层是否已删除。
5. 选 `文件 > 导出 > 图层复合到文件`，选 PNG 和目标文件夹，点 **运行**。文件名会带上复合名称。

![复合记录内容，可见性，位置，像素修改](./assets/settings.svg)
