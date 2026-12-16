---
name: bambu-studio-support-gap
title: "支撑间隙与致密接触层"
description: "分别调节上下与侧向间隙，承托悬空首道线。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["支撑", "顶部Z距离", "底部Z距离", "支撑/模型xy间距", "顶部接触面层数", "底部接触面层数"]
sources:
  - title: "Bambu Lab Wiki · 支撑耗材与支撑功能的介绍"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/support"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 支撑间隙与致密接触层

**准备 → 工艺 → 支撑 → 高级 → 顶部Z距离**设置支撑顶面与模型的垂直间隙。同料支撑可先用预设的非零值。

- 缩小间隙可减少下垂，但更易粘连。增大间隙易拆，底面会更粗糙。实际高度可能按层取整，应查看切片。

- **底部Z距离**隔开落在模型上的支撑脚。**支撑/模型xy间距**减少侧壁横向粘连。

![顶部Z距离 / 致密接触层](./assets/controls.svg)

- **顶部接触面层数**给支撑主体加致密顶层，填 0 取消。**底部接触面层数**作用于下接触面。

- 减小**顶部接触面线距**可加密走线。**主体图案线距**控制下方较疏结构。在预览中对比**支撑面**与**支撑**。
