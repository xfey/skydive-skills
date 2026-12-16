---
name: illustrator-photo-mockup
title: "模型面板：曲面贴合与符号编辑"
description: "模型面板将矢量图贴合到位图表面，可分别调整贴图位置和符号内容。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [模型, 曲面贴合, 位图, 符号]
sources:
  - title: "创建图像模型"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/traces-mockups-symbols/create-mockups-for-images.html"
  - title: "编辑模型"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/traces-mockups-symbols/edit-mockups.html"
---

# 模型面板：曲面贴合与符号编辑

模型根据图像推断表面形状。同一图形在正面较宽，移到曲面边缘时会压缩。

1. **准备选区**　按 **Cmd+G**（Windows **Ctrl+G**）编组矢量部件。位图留在组外。用**选择工具**（**V**）同时选中两者。
2. **创建**　在 `窗口 > 模型` 点**创建模型**。使用内置模板时只选矢量图，点**预览模型**。中国大陆和俄罗斯地区需通过 Creative Cloud 桌面应用安装 Illustrator 加载项。

![模型的曲面贴合 · 位图与矢量图稿 · 居中放置](./assets/setup.svg)

3. **贴合表面**　在图像上拖动图稿，外形会适应所在位置的表面。单击图像外部固定位置。
4. **重新定位或改图**　在 `窗口 > 属性` 点**编辑内容**可再次移动图稿。要修改符号本身，先双击模型组，再双击图稿。
5. **退出与分离**　按 **Esc** 逐级退出编辑。选中模型，在面板中点**释放**可分离矢量图与图像。

![位置与符号内容 · 靠侧面时随曲面收窄 · 修改符号中的图案](./assets/result.svg)
