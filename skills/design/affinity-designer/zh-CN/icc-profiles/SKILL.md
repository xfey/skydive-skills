---
name: affinity-designer-icc-profiles
title: "分配、转换与嵌入 ICC 配置文件"
description: "选择保留颜色数值，或将其换算到目标色彩空间。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["分配", "转换", "嵌入 ICC 配置文件", "颜色配置文件"]
sources:
  - title: "Affinity Designer 2 · 颜色管理"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Clr/ClrProfiles.html"
  - title: "Affinity Designer 2 · 文档设置"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/GetStarted/DocumentSetup.html"
  - title: "Affinity Designer 2 · 导出设置"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ExportPersona/exportSettings.html"
---

# 分配、转换与嵌入 ICC 配置文件

选择保留颜色数值，或将其换算到目标色彩空间。

1. 默认设置位于 **Affinity Designer > 设置 > 颜色**（Windows 为**编辑 > 设置 > 颜色**）。打开的文件通常保留原配置文件，**将打开的文件转换到工作区**可改变此行为。

2. 当前文档使用**文件 > 文档设置 > 颜色**。选择目标**颜色配置文件**。**分配**保留数值，改变其解释方式，适用于纠正错误标记。

![分配、转换与嵌入 ICC 配置文件 · 分配 · 转换 · 嵌入 ICC 配置文件](./assets/controls.svg)

3. **转换**重新计算数值以尽量维持外观。较窄色域可能永久丢失颜色差异。转换前可用软打样调整预览目标效果。

4. 在**文件 > 导出 > 高级**中，为支持的栅格格式选择 **ICC 配置文件**和**嵌入 ICC 配置文件**。PDF 使用**配置文件**与**嵌入配置文件**，供阅读器解释颜色数据。
