---
name: lightroom-classic-mask-algebra
title: "蒙版的添加、减去、相交与反转"
description: "蒙版把多个选区组件组合起来，共用一组局部调整。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["蒙版", "添加", "减去", "相交"]
sources:
  - title: "Lightroom Classic 蒙版工具"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/masking.html"
  - title: "Keyboard shortcuts for Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/introduction-to-lightroom-classic/keyboard-shortcuts.html"
---

# 蒙版的添加、减去、相交与反转

按 **Shift+W** 打开**修改照片 > 蒙版**。先选**主体**或**天空**。按 **O** 显示叠加，按 **Shift+O** 轮换叠加颜色。

1. 选中蒙版组，点**添加 > 画笔**补漏，点**减去 > 画笔**排除多选部分。两笔共用这个组的调整参数。

2. 选**… > 使用以下方式与蒙版相交**，或按住 **Option**（Windows **Alt**）显示相交。选**明亮度范围**，只保留原结果中符合亮度条件的部分。

![添加 · A ∪ B · 减去 · A − B · 相交 · A ∩ B](./assets/controls.svg)

3. 对组件执行**反转**只反转该输入，对组执行**反转蒙版**则反转组合结果。**复制并反转蒙版**另建一组，可分别调整。

4. 按 **O** 隐藏叠加，在父蒙版调曝光度。另一区域需要独立滑块时选**创建新蒙版**。双击蒙版名可重命名。
