---
name: audition-bus-routing
title: "轨道分组、总线推子与混音输出"
description: "将多条轨道输出汇入共同的增益级，并选择轨道效果相对推子的位置。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["总线轨道", "混合器", "混音轨道", "推子前"]
sources:
  - title: "使用针对 Adobe Audition 的基本多轨控件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/mixing-multitrack-sessions/basic-multitrack-controls.html"
  - title: "多轨会话中的路由和 EQ 控件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/mixing-multitrack-sessions/multitrack-routing-eq-controls.html"
  - title: "在处理多轨会话时应用效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/applying-effects/applying-effects-multitrack-editor.html"
  - title: "了解默认键盘快捷键 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# 轨道分组、总线推子与混音输出

总线对音频求和。总线推子可以像 VCA 那样统一控制组电平，各源轨推子保留原有相对设置。

1. 在`多轨 > 音轨`中添加立体声总线轨道，命名后在编辑器或**混合器**显示**输入/输出**。

2. 在每个组内轨道的**输出**菜单选同一总线。总线送到**混音**（旧版称主轨道），再在混音轨道选硬件端口对。

![剪辑效果 → 轨道 · 选择一种效果组位置 · 推子前或推子后 · 总线汇合轨道 · 混音 → 硬件](./assets/diagram.svg)

3. 按住 **⌘⇧**（Ctrl+Shift）选输出会同时分配给所有音轨。仅分组时逐条修改组内轨道。独奏总线会同时独奏分配给它的音轨。

4. 剪辑效果先送入轨道。**FX 推子前**将轨道效果组放在发送和 EQ 前，**推子后**则放在其后，此时轨道电平影响进入压缩器的信号强度。

5. 在总线上压缩可检测整组的求和信号。组内轨道的独立发送可能绕开此总线，因此拉低总线后仍可能听到返回声。
