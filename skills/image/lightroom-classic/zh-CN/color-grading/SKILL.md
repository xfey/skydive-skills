---
name: lightroom-classic-color-grading
title: "颜色分级三向色轮、混合与平衡"
description: "颜色分级分别为阴影、中间调与高光着色，用混合与平衡控制交叠和比重。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["颜色分级", "混合", "平衡", "三向色轮"]
sources:
  - title: "如何在 Lightroom Classic 中调整图像色调和颜色以及如何使用灰度"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/image-tone-color.html"
  - title: "Lightroom Classic 蒙版工具"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/masking.html"
  - title: "What's New in Lightroom Classic 16.0, Mobile & Desktop (November 2026)? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/whats-new-in-lightroom-2026-11/"
---

# 颜色分级三向色轮、混合与平衡

**修改照片 > 颜色分级**提供三向视图。选单个色轮可精确输入数值。**全局**对整个明暗范围着色。

1. 绕中心拖动改色相，向外拖增饱和度。按 **Shift** 锁定色相调饱和度，按 **Cmd**（Windows **Ctrl**）锁定饱和度调色相。
2. 冷暖分离可从阴影 **210° / 10**、高光 **40° / 8**、中间调饱和度 0 起步。色轮下的滑块调该区间的明度。

![阴影 · 210° · 中间调 · 0% · 高光 · 40°](./assets/controls.svg)

3. **混合**从 0 到 100 逐渐增加重叠。**平衡**为负扩大阴影色的比重，正值偏向高光色。改变后观察中间调染色。
4. 双击色轮中心清除该轮饱和度。16.0 中按 **Shift+W** 打开**蒙版**，选中蒙版再展开**颜色分级**即可局部分色。

![中性灰阶 · 冷阴影与暖高光](./assets/comparison.png)
