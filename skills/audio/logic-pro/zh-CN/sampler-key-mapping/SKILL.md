---
name: logic-pro-sampler-key-mapping
title: "Sampler 键范围与力度分层"
description: "按音高与力度映射多个采样，控制区域重叠时的触发方式。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["采样器", "映射", "区域", "根音键"]
sources:
  - title: "Apple · Logic Pro · 使用键映射编辑器"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgsifc861598/mac"
  - title: "Apple · Logic Pro · 通过拖放创建区域"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgsifc8654f8/mac"
  - title: "Apple · Logic Pro · 以图形方式编辑区域和组"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgsifc862585/mac"
---

# Sampler 键范围与力度分层

Sampler 的每个区域将音频文件对应到键映射上的矩形。横轴是音符编号，纵轴是力度。

1. 在乐器插槽载入 Sampler，打开 `Mapping`，显示键映射编辑器。从访达将采样拖到键盘上方创建区域。

2. 选择区域，将根音键设为采样录制音高。打开音高跟踪后，在高八度的键上演奏会升高 12 个半音。

3. 拖移区域左右边缘设置最低和最高触发键。改变覆盖范围不会移动采样起点。

![同一键范围的力度分层](./assets/diagram.svg)

4. 在同一键范围上下叠放区域。拖动上下边缘，将力度分别设为 1–63 和 64–127。范围之间留空会使相应力度无声。

5. 区域重叠时可能同时触发。出现多余的双重起音时，对照键范围与力度范围。要修剪采样本身则打开 `Zone`。
