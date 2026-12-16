---
name: bambu-studio-camera-timelapse
title: "实时画面与延时摄影模式"
description: "开启实时画面，判断平滑拍摄增加的空驶与擦料塔需求。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["设备", "设备状态", "摄像头区域", "其他", "特殊模式", "延时摄影"]
sources:
  - title: "Bambu Lab Wiki · 延时摄影介绍"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/Timelapse"
  - title: "Bambu Lab Wiki · 远程控制和监控打印机"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/remote-control"
  - title: "BambuStudio · PrintConfig.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/libslic3r/PrintConfig.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 实时画面与延时摄影模式

**设备 → 设备状态 → 摄像头区域**。已连接且带相机的打印机可点左下播放查看实时画面。传文件时画面可能暂停。

- 需要录像时，切片前设**准备 → 工艺 → 其他 → 特殊模式 → 延时摄影**。可用模式取决于打印机。

- **即拍模式**在换层时拍一帧，无需专门移开机头。各帧机头可能出现在不同位置。

![即拍模式 · 原位 / 平滑模式 · 移开再返回](./assets/controls.svg)

- **平滑模式**移开机头统一构图，可能需要擦料塔恢复挤出。切片后查看塔的占位和额外时间。

- 打印对话框提供**延时摄影**时勾选。完成后在支持的机型打开**设备 → 存储介质**，或从本地存储卡读取录像。
