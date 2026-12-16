---
name: illustrator-envelope-lettering
title: "用封套扭曲把标题贴合旗面"
description: "用顶层轮廓建立封套，分别调整文字和旗面，再用网格控制局部弯曲。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [封套扭曲, 用顶层对象建立, 变形文字, 网格]
sources:
  - title: "使用封套扭曲对象"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/reshape-transform-objects/distort-objects-with-envelopes.html"
  - title: "编辑封套内容"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/reshape-transform-objects/edit-the-contents-of-envelopes.html"
---

# 用封套扭曲把标题贴合旗面

两端保持一定高度，避免旗尾的字被挤扁。彩色旗面单独保留，用副本做封套。

1. 排好粗体标题，画一个上下边略有起伏的闭合轮廓。按 **Cmd+C**、**Cmd+F**（Windows **Ctrl+C**、**Ctrl+F**）原位复制到前面。
2. 把原彩色旗面移到文字下方。只选文字和最上层的轮廓，执行 `对象 > 封套扭曲 > 用顶层对象建立`。

![用上层路径制作封套，可编辑文字和闭合轮廓，文字沿旗面起伏](./assets/setup.svg)

3. 选 `对象 > 封套扭曲 > 编辑内容`。用**文字工具（T）**替换文案，或加宽字距改善拥挤处。
4. 在**控制**面板点**编辑封套**，用**直接选择工具（A）**对应调整上、下边缘的手柄，让波峰移动时中部不被挤扁。
5. 局部弯曲时选 `对象 > 封套扭曲 > 用网格重置`，勾选**保持封套形状**，试 **2 行 × 3 列**，用**网格工具（U）**微调内部交点。

![两种编辑层级，编辑内容，更换文字，编辑封套，移动网格点](./assets/result.svg)
