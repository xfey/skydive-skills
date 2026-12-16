---
name: lightroom-classic-raw-defaults-iso
title: "Raw 默认值与 ISO 自适应预设"
description: "Raw 默认值按相机选择起点，ISO 自适应预设在不同感光度样本之间计算校正强度。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["Raw 默认值", "ISO 自适应", "预设", "减少杂色"]
sources:
  - title: "设置 Raw 图像默认值"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/help/raw-defaults.html"
  - title: "应用预设"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/apply-presets.html"
---

# Raw 默认值与 ISO 自适应预设

在 **Lightroom Classic > 偏好设置**（Windows **编辑 > 首选项**）的**预设 > Raw 默认值**选 Adobe 默认设置、相机设置或预设。无匹配的相机设置时回退到 Adobe 默认设置。

1. 按 **D** 进入修改照片，分别编辑同一机身至少两张不同 ISO 的 Raw，给每张设置合适的手动明度降噪量。

2. 同时选中样本，在**预设 > + > 创建预设**中只勾随 ISO 变化的设置，再选**创建 ISO 自适应预设**。样本 ISO 相同时此项不可用。

![ISO 400 · 0 · ISO 800 · 5 · ISO 1600 · 10](./assets/controls.svg)

3. 若 ISO 400 设为 0，ISO 1600 设为 10，ISO 800 得到 5。中点按曝光挡数计算。

4. 返回 Raw 默认值，勾选**覆盖特定相机的主设置**，选择型号或序列号，指定预设并创建默认值。已有编辑会保留，复位时才使用新默认值。
