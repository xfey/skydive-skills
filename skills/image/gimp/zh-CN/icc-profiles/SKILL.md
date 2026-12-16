---
name: gimp-icc-profiles
title: "ICC 特性文件的指定与转换"
description: "修正错误标记，或把图像转换到目标 RGB 空间。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["指定特性文件", "ICC", "转换到特性文件", "sRGB", "色彩管理"]
sources:
  - title: "GIMP 3.0 — Assign Color Profile"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-image-color-profile-assign.html"
  - title: "GIMP 3.0 — Convert to Color Profile"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-image-color-profile-convert.html"
  - title: "GIMP 3.0 — Color Management"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-prefs-color-management.html"
---

# ICC 特性文件的指定与转换

指定改变现有数值的含义，转换会计算新数值，尽量在目标色域内保持外观。

`图像 > 色彩管理 > 指定特性文件`

1. 在对话框查看当前特性文件。只有来源未标记或标错且已知原始空间时才指定。
2. 标记正确时取消指定，改用`图像 > 色彩管理 > 转换到特性文件`切换工作空间。
3. 选目标 ICC 文件。相对色度以白点为基准保留色域内的色度值。支持时可比较感知映射。

![RGB 数值 · 颜色外观 · 目标色域](./assets/diagram.svg)

4. 在色彩管理首选项配置显示器特性文件。显示器配置用于显示环节。
5. 网页交付可把输出副本转成 sRGB，并在导出时嵌入特性文件。保留广色域母版。
