---
name: davinci-resolve-kodak-2383-halation
title: "柯达 2383 D65 印片 LUT、Cineon 转换与光晕"
description: "用 Cineon 信号驱动 D65 印片 LUT，再用 Studio 的光晕特效单独调整高光暖边。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [柯达 2383, 胶片模拟, Cineon, 光晕, LUT, Studio]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 调色师指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Colorist-Guide.pdf"
  - title: "Blackmagic Design · DaVinci Resolve 20 Colorist Guide（英文版）"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 9 · Color Management"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "不加冰Course · 柯达 2383 胶片 LUT 调色思路"
    url: "https://www.youtube.com/watch?v=g5Vb9Lu1XBU"
---

# 柯达 2383 D65 印片 LUT、Cineon 转换与光晕

从已校正的 **Rec.709 Gamma 2.4** 画面开始，DaVinci YRGB 时间线也设为同一空间。本例模拟正片风格，只有光晕特效需要 Studio。

1. 按 **Shift+6** 到 `调色` 页，在平衡节点后，用 **Option+S**（Windows **Alt+S**）依次添加 **Cineon、印片、光晕** 三个串行节点。曝光留在平衡节点调。
2. 从 `特效` 将 `色彩空间转换` 拖到 Cineon 节点。输入选 **Rec.709 / Gamma 2.4**，输出选 **Rec.709 / Cineon Film Log**，两项映射均选 `无`。此时画面对比度会降低。

![先转 Cineon 再套印片 LUT，最后在显示空间加光晕](./assets/print.svg)

3. 选中印片节点，在 `LUT > Film Looks` 双击 `Rec709 Kodak 2383 D65`。印片 LUT 已恢复显示对比度。若暗部堵死，回到 Cineon 之前提暗部。比较前后时同时旁路 **Cineon 和印片**。
4. 在光晕节点的 `特效` 中搜索 `光晕`（Halation），在染料层反射（Dye Layer Reflections）一组将强度设为 **0.200**、饱和度设为 **0.500**，放大到 100% 观察明暗交界。
5. 按 **Cmd+D**（Windows **Ctrl+D**）切换光晕节点。泛光范围过大就减小强度，细边变成一条红线就降低饱和度。

![明暗交界处的暖色光晕剖面](./assets/fringe.svg)

![夜景灯光印片与光晕效果示意](./assets/night.png)
