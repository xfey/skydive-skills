---
name: premiere-pro-synchronize-clips
title: "同步剪辑：波形、时间码与手动同步点"
description: "依据共同音频、时间码、剪辑边界或编号标记对齐不同轨道的录音和画面。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["同步剪辑", "音频波形", "时间码", "剪辑标记"]
sources:
  - title: "在 Premiere Pro 的时间轴面板中同步剪辑"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/basic-audio-editing/synchronize-clips-in-the-timeline-panel.html"
  - title: "在 Premiere 的源监视器中编辑音频片段"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/basic-audio-editing/edit-audio-clips-in-the-source-monitor.html"
  - title: "Premiere 键盘快捷键"
    url: "https://helpx.adobe.com/cn/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# 同步剪辑：波形、时间码与手动同步点

同步命令移动时间轴选区，让共同事件对齐。各文件仍能单独编辑。

1. 把各段素材放在不同的未锁定轨道。按住 **Shift** 多选剪辑，执行**剪辑 > 同步**。

2. 选**音频**，指定包含共同波形的**音轨声道**。静音或内容无关的声道无法提供匹配依据。

3. 共享录制时码时选**时间码**。**剪辑起始点**对齐入点，**剪辑结束点**对齐出点。先将对应边界修到同一事件。

![两路信号按共同事件对齐](./assets/controls.svg)

4. 内部同步点可使用各分量上编号相同的**剪辑标记**。任一分量缺少编号标记时该选项不可用。

5. 点**确定**。比较头尾波峰。固定偏移可整体移动，偏差逐渐增大时检查录制时钟与帧率解释。对齐后选中素材，用**剪辑 > 链接**一起移动。
