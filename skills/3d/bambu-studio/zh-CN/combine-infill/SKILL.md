---
name: bambu-studio-combine-infill
title: "合并填充与墙体搭接"
description: "保持精细外墙层高，按多层厚度打印稀疏填充。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["强度", "合并填充", "预览", "流量", "填充/墙 重叠"]
sources:
  - title: "Bambu Lab Wiki · 强度高级设置"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/parameter/strength-advance-settings"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 合并填充与墙体搭接

**准备 → 工艺 → 强度 → 高级 → 合并填充**将符合条件的稀疏填充合到一起打印，墙仍保持原层高。

- Studio 在喷嘴限制内选整数倍。例如 0.4 mm 喷嘴下，两层 0.20 mm 的墙可对应一次 0.40 mm 的填充。

- 在**预览**连续翻层。某层内部为空时，若下一层有较厚的稀疏路径，可能正是合并效果。

![逐层填充 / 合并填充](./assets/controls.svg)

- 对比**流量**与预计耗时。厚路径每毫米需料更多，材料流量上限可能削弱提速效果。

- 另调**填充/墙 重叠**。增大搭接可弥合边缘缝隙，过大可能在外面留下凸纹。
