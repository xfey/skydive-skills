---
name: lightroom-classic-match-total-exposures
title: "统一为选定照片曝光度与相对调整"
description: "统一为选定照片曝光度以一张已调照片为基准，补偿快门、光圈与 ISO 的差异。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["统一为选定照片曝光度", "曝光度", "快速修改照片"]
sources:
  - title: "Photoshop Lightroom Classic 中的修改照片模块选项"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/develop-module-options.html"
  - title: "在 Lightroom Classic 中使用“快速修改照片”面板"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/organize-photos-in-lightroom-classic/using-quick-develop-panel.html"
  - title: "Keyboard shortcuts for Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/introduction-to-lightroom-classic/keyboard-shortcuts.html"
---

# 统一为选定照片曝光度与相对调整

在**修改照片 > 基本 > 曝光度**调好基准亮度。选用光线一致且快门、光圈、ISO 记录完整的照片。

1. 保持基准片为现用状态，按 **Cmd**（Windows **Ctrl**）在胶片显示窗格追加目标。最亮的选中格应为基准片。
2. 执行**设置 > 统一为选定照片曝光度**，快捷键 **Cmd+Option+Shift+M**（Windows **Ctrl+Alt+Shift+M**）。图库路径为**照片 > 修改照片设置 > 统一为选定照片曝光度**。

![1/125 秒 · 0 EV · 1/250 秒 · −1 EV · 补偿 +1 EV](./assets/controls.svg)

3. 光圈和 ISO 相同时，1/250 秒比 1/125 秒少一挡光，目标曝光度应比基准高约 **1 EV**。直接同步曝光度只会复制相同滑块数值。
4. 此计算无法判断照明或闪光输出变化，应另行分组。在网格中用**快速修改照片 > 曝光度**箭头统一增减，可保留原有差值。
