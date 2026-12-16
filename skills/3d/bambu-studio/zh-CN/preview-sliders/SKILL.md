---
name: bambu-studio-preview-sliders
title: "单层隔离与路径回放"
description: "配合纵向层范围与横向移动滑块定位指定挤出路径。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["切片单盘", "预览", "切片所有盘", "跳转到层"]
sources:
  - title: "Bambu Lab Wiki · 查看切片信息"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/view-slicing-information"
  - title: "BambuStudio · IMSlider.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/IMSlider.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 单层隔离与路径回放

**准备 → 切片单盘 → 预览**。若用**切片所有盘**，先切到目标盘。右侧竖条从打印板向上对应切片层。

- 下拉上端露出内部截面。上移下端隐藏更早的层，单独查看一段层区间。

- 右键点 **+ → 跳转到层**输入层号。点右下单层图标，移动滑块逐层查看。使用可变层高时同时读取层号与 Z 高度。

![纵向 · 层范围 / 横向 · 路径进度](./assets/controls.svg)

- 拖底部横向滑块查看当前层的移动顺序。停在空隙之前，判断挤出结束和空驶开始的位置。

- 关闭单层模式并展开整个竖向范围，查看上下文。回**准备**修改后重新切片以更新两个滑块。
