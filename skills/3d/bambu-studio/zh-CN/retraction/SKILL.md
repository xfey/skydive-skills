---
name: bambu-studio-retraction
title: "回抽覆盖与 Z 抬升"
description: "分别设置耗材回抽量、空驶触发距离与喷嘴抬升量。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["耗材丝", "耗材丝设置", "参数覆盖", "回抽", "长度", "回抽速度"]
sources:
  - title: "Bambu Lab Wiki · 回抽设置"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/parameter/retraction"
  - title: "BambuStudio · Tab.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Tab.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 回抽覆盖与 Z 抬升

**准备 → 耗材丝 → 编辑图标 → 耗材丝设置 → 参数覆盖 → 回抽**。勾选字段可对当前耗材覆盖打印机挤出机参数，取消勾选恢复继承。

- **长度**指定空驶前回抽多少毫米耗材。过小易拉丝，过大可能使重新出料延迟。

- **回抽速度**和**装填速度**分别控制抽回与送回。**空驶距离阈值**可减少短移动上的回抽。

![普通 · 先抬升 / 斜向 · 边走边升](./assets/controls.svg)

- **回抽时抬升Z**按毫米抬喷嘴。**Z抬升方式 → 普通**垂直抬升，**斜向**边走边抬，**螺旋**沿曲线抬升。

- 用 Z 上下限限定抬升区间。**回抽时擦拭**在抽回时沿已有路径移动。对比空驶路线及重新起线的痕迹。
