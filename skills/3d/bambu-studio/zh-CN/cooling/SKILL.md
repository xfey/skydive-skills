---
name: bambu-studio-cooling
title: "冷却阈值、悬垂与辅助风扇"
description: "按层时间调整风扇转速，区分桥接冷却与辅助送风。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["耗材丝", "耗材丝设置", "冷却模式", "部件冷却风扇", "起始层风扇", "满速风扇在"]
sources:
  - title: "Bambu Lab Wiki · 冷却模式"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/auto-cooling"
  - title: "BambuStudio · Tab.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Tab.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 冷却阈值、悬垂与辅助风扇

**准备 → 耗材丝 → 编辑图标 → 耗材丝设置 → 冷却模式 → 部件冷却风扇**。用**起始层风扇**和**满速风扇在**设起始阶段的转速变化。

- **最小风扇速度阈值**把低转速与较长层时间配对，**最大风扇速度阈值**把高转速与短时间配对，中间按时间插值。

- 启用**降低打印速度 以得到更好的冷却**给小层更多时间。**最小打印速度**限制这项降速的下限。

![短层 · 高转速 / 长层 · 低转速](./assets/controls.svg)

- **悬垂/桥接强制冷却**配合**冷却悬空阈值**和**悬垂风扇速度**，在普通分层冷却之外加强送风。

- 有对应硬件时单独调**辅助部件冷却风扇**。对比**预览 → 风扇速度**与**层时间**查看短层的部件风扇变化。
