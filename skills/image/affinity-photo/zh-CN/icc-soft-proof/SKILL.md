---
name: affinity-photo-icc-soft-proof
title: "ICC 转换与 CMYK 软打样"
description: "模拟印刷配置文件、定位超色域颜色，并避免把打样模拟效果写入成品。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["ICC", "CMYK", "渲染意图", "软打样", "色域检查", "导出"]
sources:
  - title: "Affinity Photo 2 · 颜色管理"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Clr/ClrProfiles.html"
  - title: "Affinity Photo 2 · 软打样调整"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Adjustments/adjustment_softProof.html"
---

# ICC 转换与 CMYK 软打样

模拟印刷配置文件、定位超色域颜色，并避免把打样模拟效果写入成品。

1. 从 **图层 > 调整 > 软打样** 添加调整，置于作品上方。将印刷设备与纸张对应的 ICC 文件设为 **打样配置文件**。在模拟层下方校色。

2. 比较 **感知** 与 **相对色度**，前者侧重颜色间的关系，后者侧重色域内准确度。**黑点补偿** 将暗部对比映射至打样配置文件。

![ICC 转换与 CMYK 软打样 · 软打样 · 色域检查 · 导出](./assets/controls.svg)

3. **色域检查** 用灰色标出没有对应 CMYK 颜色的 RGB 区域。导出或打印前关闭检查并隐藏整个打样层，否则模拟效果会写入输出。

4. 实际转换使用 **文档 > 转换格式/ICC 配置文件**，指定 CMYK 与目标配置文件。在 **文件 > 导出** 中为支持的格式启用 **嵌入 ICC 配置文件**。
