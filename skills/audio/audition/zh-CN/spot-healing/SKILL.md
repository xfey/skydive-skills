---
name: audition-spot-healing
title: "污点修复画笔与自动修复"
description: "根据周围音频修复孤立的频谱瑕疵，保留相邻频率。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["污点修复画笔", "自动修复", "频谱频率显示"]
sources:
  - title: "在 Adobe Audition 中选择音频和音频范围 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/selecting-audio.html"
  - title: "应用降噪技术和恢复效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/noise-reduction-restoration-effects.html"
---

# 污点修复画笔与自动修复

短促的宽频咔嗒声常呈垂直亮线，穿过持续的水平频带。

1. 在**波形**中按 **⇧D**（Shift+D）。右键拖过亮线对应的时间标尺放大，再按 **B** 选**污点修复画笔**。

2. 将画笔**大小**设得略宽于瑕疵，沿亮线涂抹。横向涂得过宽会选中前后音频。

![咔嗒声 · 竖向亮线 · 污点修复画笔 · 覆盖瑕疵 · 自动修复 · 保留邻近细节](./assets/diagram.svg)

3. 按住鼠标或拖动即可修复。短按通常只移动播放头，可在常规首选项中用**按下鼠标创建圆形选区**改变此行为。

4. 复杂轮廓可先用**套索选择**，按住 **Option**（Alt）拖动扣除多选区域，再选`收藏夹 > 自动修复`。

5. **自动修复**的选区最长四秒。较长且反复出现的声音，可在**声音移除**中用单独的一次发声建立模型。
