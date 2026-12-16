---
name: audition-clip-edits
title: "剃刀拆分、滑动编辑与波纹删除范围"
description: "跨轨拆分，在固定剪辑内移动源内容，或只收拢指定轨道的间隔。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["剃刀", "拆分所有剪辑", "滑动", "波纹删除"]
sources:
  - title: "了解如何编辑和排列剪辑 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/mixing-multitrack-sessions/arranging-editing-multitrack-clips.html"
  - title: "了解默认键盘快捷键 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/keyboard-shortcuts/default-keyboard-shortcuts.html"
  - title: "使用可视键盘快捷键和自定义快捷键 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/workspace-and-setup/finding-customizing-shortcuts.html"
---

# 剃刀拆分、滑动编辑与波纹删除范围

拆分创建新边界，滑动只改变剪辑引用的源区间，时间轴两端保持不动。

1. 多轨中按 **R** 使用剃刀的**拆分选定的剪辑**，单击剪切位置。长按工具栏图标可查看两种工具。

2. 再按一次 **R**（**R R**）切到**拆分所有剪辑**。在编辑器中按 **Shift** 切换模式。所有经过该时间点的剪辑都可被拆分。

![R · 剃刀 · 单个剪辑 · R R · 全部拆分 · 共同剪切点 · Y · 滑动 · 剪辑边缘固定](./assets/diagram.svg)

3. 拖侧边修剪。对已修剪或循环的剪辑，用**滑动**（**Y**）在内部拖动，移动范围取决于可用源素材。

4. 要平移整个剪辑，用 **⌥,** 或 **⌥.**（Alt+逗号或 Alt+句号）微移。**⌥↑/↓**（Alt+上/下箭头）可跨轨移动。

5. 在`编辑 > 波纹删除`中选**全部轨道内的时间选择**保持各轨相对同步，选**选定轨道内的时间选择**只收拢当前轨。
