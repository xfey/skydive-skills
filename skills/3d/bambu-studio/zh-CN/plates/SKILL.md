---
name: bambu-studio-plates
title: "多盘选择、锁定与切片"
description: "跨盘移动对象，指定参与全局整理的盘。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["添加新盘", "锁定当前盘", "切片单盘", "切片所有盘", "预览"]
sources:
  - title: "Bambu Lab Wiki · 盘功能介绍"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/plates_management"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 多盘选择、锁定与切片

**准备 → 添加新盘**增加打印区域。点击盘内空白处切换当前盘，用盘名区分批次。

- 把对象拖到目标盘，检查整个底面是否位于可打印轮廓内，并避开禁用角区。

- 在盘边选**锁定当前盘**，全局整理和自动朝向时保留布局。解锁后对象重新参与计算。

![当前盘 / 锁定布局](./assets/controls.svg)

- **切片单盘**计算当前盘。展开箭头选**切片所有盘**处理整个项目，在**预览**比较各盘估算。

- 在预览中换盘可切换显示路径与打印目标。各盘分别有自己的首层和任务。
