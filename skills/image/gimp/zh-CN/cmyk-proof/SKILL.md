---
name: gimp-cmyk-proof
title: "CMYK 软打样与超色域警告"
description: "在 RGB 编辑文档中模拟特定油墨和纸张的印刷色彩。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["软打样特性文件", "CMYK", "启用软打样", "ICC", "再现意图"]
sources:
  - title: "GIMP 3.0 — Soft-Proof Profile"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-image-soft-proof-profile-assign.html"
  - title: "GIMP 3.0 — Proof Colors"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-view-soft-proof-view.html"
  - title: "GIMP 3.0 — Mark Out Of Gamut Colors"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-view-soft-mark-out-of-gamut.html"
---

# CMYK 软打样与超色域警告

软打样改变预览。输出 CMYK 文件还需所选导出器支持。

`图像 > 色彩管理 > 软打样特性文件`

1. 载入印厂为指定油墨、纸张和印刷条件提供的 ICC 特性文件。保留原图的 RGB 特性文件。
2. 在图像的色彩管理中选软打样再现意图。比较相对色度配合黑点补偿与感知的差异。
3. 启用`视图 > 色彩管理 > 启用软打样`。新建另一视图并关闭打样，便于并排对比。

![RGB 色域 · 印刷模拟 · 超色域](./assets/diagram.svg)

4. 开启`视图 > 色彩管理 > 显示超色域警告`。警告叠色标示问题色，不会写进像素。
5. 局部降低色度，关闭警告再看效果。线性编码打样异常时可按手册建议对照非线性副本。
