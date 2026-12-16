---
name: audition-effects-rack
title: "效果组的作用范围、顺序与预渲染"
description: "给采样、剪辑或轨道添加效果链，比较旁路状态并缓存高负载处理。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["效果组", "剪辑效果", "轨道效果", "预渲染"]
sources:
  - title: "在 Audition 中使用效果控件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/applying-effects/effects-controls.html"
  - title: "使用波形编辑器并应用效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/applying-effects/applying-effects-waveform-editor.html"
  - title: "在处理多轨会话时应用效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/applying-effects/applying-effects-multitrack-editor.html"
---

# 效果组的作用范围、顺序与预渲染

每个效果组从上到下依次处理最多 16 个插槽。调整顺序会改变下一级收到的信号。

1. 打开`窗口 > 效果组`。用插槽菜单插入效果，拖动调整顺序。均衡器放在压缩器之前会改变检测信号。

2. 用插槽**电源**旁路单个效果，用主**电源**旁路全组。**混合**从 0% 干声到 100% 湿声。保存效果组预设可保留顺序和设置。

![效果组 · 插槽 1 → 16 · 波形 · 选区 → 应用 · 多轨 · 剪辑效果 → 轨道效果](./assets/diagram.svg)

3. 在波形的**处理**菜单选当前选区或整个文件，再点**应用**。标有**（处理）**的效果需从效果菜单单独运行。

4. 多轨中选**剪辑效果**局部处理，或用**轨道效果**处理整轨。**FX 推子前/推子后**将整组轨道效果移到发送和 EQ 之前或之后。

5. **预渲染轨道**在暂停时缓存音轨处理结果，修改后重新渲染。此功能类似冻结轨道，总线和混音轨道没有该选项。
