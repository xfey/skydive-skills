---
name: obs-studio-crop-pad
title: "场景项裁剪与源填充"
description: "用边框手柄单独裁剪一次放置，或用滤镜改变共享源尺寸。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["裁剪", "裁剪/填充", "相对"]
sources:
  - title: "Keyboard Shortcuts"
    url: "https://obsproject.com/zh-cn/kb/keyboard-shortcuts"
  - title: "Crop/Pad Filter"
    url: "https://obsproject.com/zh-cn/kb/crop-pad-filter"
  - title: "OBS Studio · obs-filters · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/zh-CN.ini"
---

# 场景项裁剪与源填充

场景项裁剪只跟随当前放置。源滤镜会改变提供给所有引用和后续效果的图像。

1. 选中未锁定的项目。按住 **Option** 向内拖手柄（Windows/Linux 用 **Alt**），绿色边线标记裁剪侧，向外拖可恢复内容。

2. 按住 **Shift** 拖动会拉伸画面。按 **⌘E**（**Ctrl+E**）在`裁剪`输入精确边距，单位为场景项缩放前的源像素。

3. 需要共享裁剪时，右击源打开`滤镜`，在`效果滤镜`中添加`裁剪/填充`。勾选`相对`后按四边输入数值。

![宽 200 像素的源左右各裁或补 20 后变为 160 或 240](./assets/diagram.svg)

4. 正值裁去内容，负值补透明区域。输出宽度 = 输入宽度 − 左侧 − 右侧，因此两侧各填 −20 会增加 40 像素。

5. 取消`相对`后用`左`、`顶部`、`宽度`和`高度`指定固定区域。若蒙版要贴合裁后画面，把裁剪放在蒙版之前。
