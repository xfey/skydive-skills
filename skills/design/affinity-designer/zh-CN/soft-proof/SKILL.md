---
name: affinity-designer-soft-proof
title: "软打样与色域警告"
description: "预览印刷配置文件、比较渲染意图并识别色域外颜色。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["打样配置文件", "色域检查", "隐藏打样", "软打样"]
sources:
  - title: "Affinity Designer 2 · 软打样调整"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Adjustments/adjustment_softProof.html"
  - title: "Affinity Designer 2 · 颜色管理"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Clr/ClrProfiles.html"
  - title: "Affinity Designer 2 · 应用调整"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Adjustments/adjustment_applying.html"
---

# 软打样与色域警告

预览印刷配置文件、比较渲染意图并识别色域外颜色。

1. 选择**图层 > 新调整 > 软打样**。把调整置于所有待预览内容上方。将**打样配置文件**设为目标打印机与纸张的配置文件。文档配置文件保持不变。

2. 在**渲染意图**下，对照保持色彩关系的**感知**与按源和目标白点映射的**相对色度**。用**绝对色度**模拟源白点。

![软打样与色域警告 · 打样配置文件 · 色域检查 · 隐藏打样](./assets/controls.svg)

3. 切换**黑点补偿**比较暗部细节。开启**色域检查**，没有对应 CMYK 颜色的 RGB 色会显示为灰色。在打样图层下方修正受影响的颜色。

4. 关闭色域警告恢复正常模拟。打印或导出前隐藏或删除整个软打样调整。若保持可见，模拟效果也会进入交付图稿。
