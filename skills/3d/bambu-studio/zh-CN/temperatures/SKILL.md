---
name: bambu-studio-temperatures
title: "按层设置喷嘴与热床温度"
description: "编辑当前板面温度行，区分建议范围与实际目标温度。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["耗材丝", "耗材丝设置", "打印温度", "建议喷嘴温度", "喷嘴", "首层"]
sources:
  - title: "Bambu Lab Wiki · 如何创建自定义预设"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/preset"
  - title: "BambuStudio · Tab.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Tab.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 按层设置喷嘴与热床温度

**准备 → 耗材丝 → 编辑图标 → 耗材丝设置 → 耗材丝 → 打印温度**。打开零件实际分配的材料编号。

- **建议喷嘴温度**描述范围。在**喷嘴**行的**首层**与**其它层**分别填实际目标温度，单位 °C。

- 按初始铺展调整首层温度，按稳定挤出和层间结合调后续温度。两者都要符合材料适用范围。

![喷嘴 · 首层至其它层 / 热床 · 首层至其它层](./assets/controls.svg)

- 热床要找到与**打印板类型**相符的行。改另一行不影响当前板。若不支持的组合标 0，应换兼容板面。

- 保存具名预设并重新切片。**预览 → 温度**查看喷嘴目标，打印时在**设备**查看喷嘴与热床实测值。
