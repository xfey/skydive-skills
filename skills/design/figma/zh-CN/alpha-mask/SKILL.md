---
name: figma-alpha-mask
title: "蒙版类型、图层顺序与透明度渐变"
description: "控制蒙版作用范围与渐隐位置，独立调整图片裁剪。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [透明蒙版, 渐变, 图片裁剪, 蒙版组]
sources:
  - title: "Masks"
    url: "https://help.figma.com/hc/en-us/articles/360040450253-Masks"
  - title: "Use gradients as a fill or stroke"
    url: "https://help.figma.com/hc/en-us/articles/34208860210199-Use-gradients-as-a-fill-or-stroke"
  - title: "Crop an image"
    url: "https://help.figma.com/hc/en-us/articles/360040675194-Crop-an-image"
---

# 蒙版类型、图层顺序与透明度渐变

蒙版作用于其上方同级图层，直到下一蒙版或所属组边界。用蒙版组隔离作用范围。

- 按 **Cmd+Shift+K**（Windows **Ctrl+Shift+K**）置入图片。在 **Layers** 中将蒙版源放到需要显示的各层下方。

- 选蒙版与受影响图层，按 **Control+Cmd+M**（Windows **Ctrl+Alt+M**）或在快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜 **Use as mask**。进入生成的组选择蒙版层。

- 在 **Mask** 中按依据选类型。**Alpha** 读取不透明度，**Vector** 读取路径轮廓，**Luminance** 按亮度控制显示。

![透明度渐变控制组内内容，组外图层保持原不透明度](./assets/alpha-mask.svg)

- 使用 **Alpha** 时，在 **Fill → Linear** 将两个色标的不透明度设成 0% 和 100%。拖动色标调整渐隐范围。两个色标都不透明时，改变颜色也不会产生透明渐变。

- 双击图片进入 **Crop**，调整位置后按 **Enter**，蒙版轮廓保持不变。
