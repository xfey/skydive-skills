---
name: fl-studio-slicex
title: "Slicex 双采样盘、区域滤波与输出"
description: "把鼓切片映射到音符，共用发音控制器并逐区设置混音器输出偏移。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Slicex", "区域设置", "输出偏移"]
sources:
  - title: "Image-Line · Slicex"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Slicex.htm"
  - title: "Image-Line · Slicex - Articulation Panel"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Slicex%20Articulator.htm"
  - title: "Image-Line · Slicex - Wave Editor"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Slicex%20Editor.htm"
---

# Slicex 双采样盘、区域滤波与输出

1. 选择【添加 > Slicex】，将循环拖到波形编辑器的 A 或 B 盘。已有切片标记优先，否则 Slicex 自动检测瞬态。

2. 将区域边界移到起音处，或用区域菜单的自动切片选项。右键点击区域听原声，按对应琴键听经过发音处理的结果。

3. 在钢琴卷帘（**F7**）中各映射音高触发对应区域。横移音符改变触发时间，纵移替换切片。可用插件键盘确认分配关系。

![采样盘 A → 按瞬态切片 · 钢琴卷帘 → 重排触发顺序 · 输出 +2 → 插入轨 5 → 7](./assets/diagram.svg)

4. 在区域设置选择标记。给 FILTER 指定 ART 组，选择 LP、BP 或 HP，再调 CUT 和 RES。使用同一发音控制器的区域共用设置。

5. FL Studio 2024–2025 的 OUT 是相对 Slicex 基础轨的混音器偏移。插件位于插入轨 5 时，OUT 设 2 将该区域送到轨道 7。留空跟随基础轨。
