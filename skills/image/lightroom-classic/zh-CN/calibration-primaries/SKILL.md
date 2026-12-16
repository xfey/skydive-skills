---
name: lightroom-classic-calibration-primaries
title: "校准的三原色、阴影色调与处理版本"
description: "校准改变 RGB 三原色的混色基础，影响范围会延伸到其他色系。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["校准", "红原色", "蓝原色", "处理版本"]
sources:
  - title: "如何在 Lightroom Classic 中调整图像色调和颜色以及如何使用灰度"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/image-tone-color.html"
  - title: "Photoshop Lightroom Classic 中的修改照片模块选项"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/develop-module-options.html"
---

# 校准的三原色、阴影色调与处理版本

打开**修改照片**右侧靠下的**校准**面板。先在**基本 > 配置文件**选定渲染基础，再保持配置文件不变比较三原色。

1. 旧照片先看**处理版本**。更换版本可能改变色调控件与渲染。按 **Cmd+N**（Windows **Ctrl+N**）存快照再比较。

2. 白平衡校正后仍有暗部偏色，用**阴影 > 色调**。负值偏绿，正值偏洋红，观察较暗的中性区域。

![红原色 · 绿原色 · 蓝原色](./assets/controls.svg)

3. 一次只试调一个**原色 > 色相**，先增减 5 至 10。蓝原色向青偏移时含蓝的混合色也会变化。用**饱和度**调该原色的强度。

4. 双击滑块名称复位。按住面板眼睛图标比较中性色与混合色。只需微调狭窄色域时，在**混色器 > 点颜色**收尾。
