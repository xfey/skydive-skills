---
name: capture-one-clipboard-layers
title: "调整剪贴板的参数筛选与图层传递"
description: "全局剪贴板可组合复制工具参数和指定图层。工具标题栏的双箭头只传递该工具设置。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["调整剪贴板", "自动选择", "复制调整", "应用调整", "Adjustments Clipboard", "Autoselect", "Copy Adjustments", "Apply Adjustments"]
sources:
  - title: "Copy and Apply adjustments and layers"
    url: "https://support.captureone.com/hc/en-us/articles/360002401957-Copy-and-Apply-adjustments-and-layers"
  - title: "Adjustments Clipboard Tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002485038-Adjustments-Clipboard-Tool"
  - title: "AI Masking"
    url: "https://support.captureone.com/hc/en-us/articles/14055231933853-AI-Masking"
---

# 调整剪贴板的参数筛选与图层传递

全局剪贴板可组合复制工具参数和指定图层。工具标题栏的双箭头只传递该工具设置。

1. 在**调整剪贴板 > … > 自动选择**中选**已调整**。选**已调整但构图除外**跳过裁剪、旋转和梯形校正，选**无**则手动勾选。

2. 选源图按 **⇧⌘C**（Windows **Ctrl+Shift+C**）。展开**图层**，只勾要传递的层，取消其他项目，包括不需要的全局曝光。

![主变体 (复制调整) · 剪贴板 (勾选图层) · 应用 (选定的目标)](./assets/controls.svg)

3. 选目标，开启**图像 > 编辑所有选定项**，按 **⇧⌘V**（Windows **Ctrl+Shift+V**）。AI 蒙版逐张重算，手绘蒙版需留意位置是否对应。

4. 图层通常追加到原有图层上方。16.7.3 起遇到同名图层可选**跳过、添加为副本**或**替换**，决定保留哪个版本。
