---
name: audition-automation-lanes
title: "剪辑包络与轨道自动化通道"
description: "决定关键帧随剪辑移动还是固定在会话时间线上。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["剪辑包络", "自动化通道", "关键帧"]
sources:
  - title: "在 Adobe Audition CC 中使用包络自动混音 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/mixing-multitrack-sessions/automating-mixes-envelopes1.html"
  - title: "在处理多轨会话时应用效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/applying-effects/applying-effects-multitrack-editor.html"
---

# 剪辑包络与轨道自动化通道

剪辑包络跟随素材移动，轨道自动化留在会话时间点，作用于此时经过轨道的声音。

1. 多轨中开启`多轨 > 启用剪辑关键帧编辑`。黄色剪辑线控制音量。立体声轨道的蓝色声像线上端为最左，下端为最右。

2. 在剪辑右上角的参数菜单显示效果参数或**组电源**。星号表示这个参数已有编辑过的关键帧。

![线性 · 点间匀速变化 · 保持 · 下一点跳变 · 样条曲线 · 平滑过渡](./assets/diagram.svg)

3. 单击包络加点。外侧两点保持原电平，移动中间两点形成局部下凹。

4. 轨道自动化需展开**读取**旁的三角形。在**显示包络**选轨道音量、声像或效果参数。各参数有独立包络。

5. 开关用**保持**，匀速变化用线性。要平滑变化可右键包络选**样条曲线**。通过**编辑关键帧**输入精确值。
