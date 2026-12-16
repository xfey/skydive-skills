---
name: bambu-studio-wall-order
title: "墙顺序与悬垂搭接"
description: "指定墙的先后顺序，判断外侧料线的支撑来源。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["质量", "墙顺序", "强度", "墙层数", "内墙/外墙", "外墙/内墙"]
sources:
  - title: "Bambu Lab Wiki · Bambu Studio 质量高级设置"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/parameter/quality-advance-settings"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 墙顺序与悬垂搭接

**准备 → 工艺 → 质量 → 高级 → 墙顺序**改变同层走线顺序。圈数在**强度 → 墙层数**另设。

- **内墙/外墙**从内向外打印。斜面伸出下层时，外侧料线可侧向粘在已打好的内墙上。

- **外墙/内墙**先确定外轮廓，减少内墙先打造成的外挤。垂直尺寸与悬空边缘应分别比较。

![内墙先打 / 外墙先打](./assets/controls.svg)

- 至少三圈时，**内墙/外墙/内墙**先打一条内部路径，再打外墙，最后补其余墙线。

- 在**预览**隔离单层，拖底部路径滑块。观察悬垂附近先打哪道墙，以及它与已有材料的接触。
