---
name: audition-sends
title: "推子前与推子后的并行发送"
description: "将源信号分为主输出和独立声像的发送，决定发送量是否跟随推子。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["发送", "推子前", "推子后", "总线"]
sources:
  - title: "多轨会话中的路由和 EQ 控件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/mixing-multitrack-sessions/multitrack-routing-eq-controls.html"
  - title: "在处理多轨会话时应用效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/applying-effects/applying-effects-multitrack-editor.html"
  - title: "了解默认键盘快捷键 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# 推子前与推子后的并行发送

输出决定主路径，发送另取一路信号，有独立音量和声像。

1. 从`多轨 > 音轨`添加总线。源轨**输出**和总线输出均指向**混音**。并行混响时将总线效果设为全湿。

2. 在`窗口 > 混合器`展开**发送**。打开插槽**电源**，在发送菜单选总线，调发送的**音量**与**声像**。

![并行发送 · 主路 + 返回 · 推子前 · 发送量保持不变 · 推子后 · 发送随推子淡出](./assets/diagram.svg)

3. **推子前**适合不随源轨推子移动的监听馈送。这样连接的混响在干声淡出时仍会收到信号。

4. **推子后**保持比例。源轨降低 6 dB，发送输入也降低 6 dB，已有尾音仍自然衰减。

5. 按住 **⌘**（Ctrl）拖动旋钮微调，按住 **Shift** 拖动大幅调整。总线推子统一控制该路返回。
