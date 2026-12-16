---
name: premiere-pro-audio-crossfades
title: "音频交叉淡化：恒定增益、恒定功率与指数淡化"
description: "选择淡化曲线并控制相邻音频剪辑边界的重叠区间。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["交叉淡化", "恒定功率", "恒定增益", "淡化手柄"]
sources:
  - title: "在 Premiere 中应用音频交叉淡化过渡效果"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/apply-audio-transitions/audio-crossfade-transitions.html"
  - title: "在 Premiere 中创建音频交叉淡化"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/apply-audio-transitions/crossfade-between-audio-clips.html"
  - title: "Premiere 键盘快捷键"
    url: "https://helpx.adobe.com/cn/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# 音频交叉淡化：恒定增益、恒定功率与指数淡化

交叉淡化使切点两侧的源音频重叠，曲线决定两侧随时间变化的音量比例。

1. 修剪相邻剪辑留出余量。按 **Shift+7** 打开**效果**，展开**音频过渡 > 交叉淡化**，将过渡拖到切点。

2. **恒定增益**线性改变两侧振幅，中点各约为一半。两路声音不相关时中点听感可能偏弱。

3. **恒定功率**用互补曲线减轻不相关信号在中点的音量下陷。高度相关的副本可能在中点抬高电平。

![音频切点两侧的振幅包络](./assets/controls.svg)

4. **指数淡化**使用弯曲的衰减曲线。拖到独立边缘可从静音淡入或淡出至静音。选切点按 **Shift+Cmd+D**（Windows **Ctrl+Shift+D**）应用默认音频过渡。

5. 交互调整时拉高音轨，拖动剪辑上角的淡化手柄跨过相邻剪辑。按住 **Shift** 可仅调整一侧。
