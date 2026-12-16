---
name: affinity-photo-live-filter-scope
title: "实时滤镜的作用范围、顺序与蒙版"
description: "把滤镜限制到图层、分组或选区，并用堆叠顺序控制输入。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["实时滤镜", "蒙版", "图层", "顶层", "嵌套", "选区"]
sources:
  - title: "Affinity Photo 2 · 使用实时滤镜"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Layers/livefilters.html"
  - title: "Affinity Photo 2 · 图层面板（Photo 角色）"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Panels/layersPanel.html"
---

# 实时滤镜的作用范围、顺序与蒙版

把滤镜限制到图层、分组或选区，并用堆叠顺序控制输入。

1. 选中图层，用 **图层 > 新建实时滤镜图层** 或图层面板的 **实时滤镜**。已有像素选取项会成为滤镜的初始蒙版。

2. 将滤镜拖到图层或分组上可限定作用范围。拖至多层上方的顶层位置会处理下方合成结果。下移可排除上方图层。

![实时滤镜的作用范围、顺序与蒙版 · 顶层 · 嵌套 · 选区](./assets/controls.svg)

3. 选中滤镜缩略图，用 **擦除画笔工具** 局部移除效果，**绘图画笔工具** 恢复效果，或用 **渐变工具** 建立渐变过渡。

4. 双击滤镜修改参数。关闭对话框保留可编辑图层，**合并** 将效果写入下方图层，**删除** 只移除滤镜。
