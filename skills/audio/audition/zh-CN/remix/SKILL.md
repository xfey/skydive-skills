---
name: audition-remix
title: "重新混音的目标时长与过渡匹配"
description: "重排音乐段落，约束剪辑密度，用拉伸补齐剩余时长差。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["重新混合", "目标持续时间", "音色", "和声"]
sources:
  - title: "在多轨会话中创建重新混合 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/mixing-multitrack-sessions/creating-remix.html"
  - title: "了解如何编辑音频和使用“基本声音”面板 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/essential-sound-panel.html"
---

# 重新混音的目标时长与过渡匹配

重新混合会寻找可衔接的乐段。优先保持节拍时，结果可能与目标时长略有偏差。

1. 在多轨选中音乐剪辑，选择`剪辑 > 重新混合 > 启用重新混合`。分析完成后拖动边缘手柄。

2. 在`属性 > 重新混合`输入**目标持续时间**。展开**高级**，用**最大容差**限制允许的误差。

![分析 · 按节拍划分乐段 · 重新混合 · 重排或跳过乐段 · 精确持续时间 · 拉伸补齐差值](./assets/diagram.svg)

3. **编辑长度**偏**短**时接点更多，偏**长**时保留长乐句。**最小循环**用节拍数限制可复用的最短段落。

4. **功能**偏**音色**时优先匹配声音质感，偏**和声**时更关注旋律和和弦的连贯性。

5. 需要固定终点时启用**拉伸到精确的持续时间**。用剪辑菜单中的还原重新混合命令恢复原有编排。
