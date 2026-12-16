---
name: lightroom-classic-soft-proofing
title: "软打样、色域警告与打样副本"
description: "软打样预览输出配置文件的效果，并用虚拟副本保存针对打印的校正。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["软打样", "色域", "ICC", "打样副本"]
sources:
  - title: "Photoshop Lightroom Classic 中的修改照片模块选项"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/develop-module-options.html"
  - title: "如何在 Lightroom Classic 中管理颜色"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/workspace/color-management.html"
  - title: "在 Lightroom Classic 中使用打印作业选项和设置"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/print-photos/print-job-options-settings.html"
---

# 软打样、色域警告与打样副本

按 **D** 进入修改照片，按 **S** 切换**软打样**。按 **T** 显示工具栏复选框。直方图区域切换到打样控件。

1. 从**配置文件 > 其他**启用与打印机、墨水和纸张匹配的 ICC 配置文件。选中后如支持可勾**模拟纸张和油墨**，预估纸白和最深黑。
2. 比较两种意图。**可感知**侧重颜色间的视觉关系，**相对比色**保留域内色并映射超域色。具体效果取决于配置文件。

![显示器超色域 · 目标超色域 · 两者均超出](./assets/controls.svg)

3. 点上方警告图标。蓝色超出显示器色域，红色超出目标色域，粉色超出两者。**Shift+S** 切换目标警告。
4. 先点**创建打样副本**再修饱和度或暗部。打印该副本时沿用同一配置文件和意图。屏幕交付时导出到对应 RGB 空间。
