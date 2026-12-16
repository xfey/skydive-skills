---
name: illustrator-envelope-lettering
title: "封套扭曲：顶层对象、内容与网格编辑"
description: "封套扭曲将原始图稿与变形分开，可分别修改文字、外轮廓和内部网格。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [封套扭曲, 用顶层对象建立, 变形, 网格]
sources:
  - title: "使用封套扭曲对象"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/reshape-transform-objects/distort-objects-with-envelopes.html"
  - title: "编辑封套内容"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/reshape-transform-objects/edit-the-contents-of-envelopes.html"
---

# 封套扭曲：顶层对象、内容与网格编辑

封套将图稿映射到指定边界。预设变形控制整体形状，网格则提供局部控制点。

1. **使用轮廓**　将闭合路径放在内容上方，选中两者，执行 `对象 > 封套扭曲 > 用顶层对象建立`（**Option+Cmd+C**，Windows **Alt+Ctrl+C**）。顶层路径成为封套。
2. **选择其他方式**　同一菜单中的**用变形建立**提供预设样式和弯曲参数。**用网格建立**按指定行列数创建矩形网格。

![用顶层对象建立封套 · 可编辑文字和闭合路径 · 文字贴合封套轮廓](./assets/setup.svg)

3. **修改原稿**　选 `对象 > 封套扭曲 > 编辑内容`。用**文字工具**（**T**）修改可编辑文字，或用**直接选择工具**（**A**）修改原路径。
4. **调整变形**　在**控制**面板点**编辑封套**。用 **A** 拖锚点或用**网格工具**（**U**）加点。重建网格时选**用网格重置**并勾选**保持封套形状**。大范围弯曲可从 2 行 × 3 列开始。
5. **移除封套**　**释放**分离未变形的原稿和封套形状。**扩展**保留扭曲后的结果，移除可编辑封套。

![两种编辑层级 · 编辑内容，更换文字 · 编辑封套，移动网格点](./assets/result.svg)
