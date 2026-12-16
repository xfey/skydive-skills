---
name: audition-auto-ducking
title: "基本声音自动闪避包络"
description: "依据已分类的触发剪辑生成音乐或环境音量变化，剪辑改动后更新包络。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["闪避", "基本声音", "降低幅度", "淡化"]
sources:
  - title: "了解如何编辑音频和使用“基本声音”面板 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/essential-sound-panel.html"
  - title: "在 Adobe Audition CC 中使用包络自动混音 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/mixing-multitrack-sessions/automating-mixes-envelopes1.html"
---

# 基本声音自动闪避包络

触发类型决定何时避让，音量变化作用于音乐或环境剪辑。

1. 打开`窗口 > 基本声音`。将语音标为**对话**，需降低的剪辑标为**音乐**或**环境**，再选中后者。

2. 启用**闪避**，在**避让对象**选**对话**。若音效也需触发避让，再加入 **SFX**。

![对话 · 触发区间 · 降低幅度 · 下凹深度 · 淡化 · 延长过渡](./assets/diagram.svg)

3. 提高**灵敏度**可包含更轻的触发声。用**降低幅度**控制深度。降低 9 dB 会让 −12 dB 的电平在避让期间变成 −21 dB。

4. 调**淡化**改变进入和恢复速度。短过渡紧随短暂停顿，长过渡可平滑相邻语句之间的音量波动。

5. **监视剪辑更改**会在编辑后更新生成的包络。关闭监视时，移动触发剪辑后点**重新分析剪辑**重新生成。
