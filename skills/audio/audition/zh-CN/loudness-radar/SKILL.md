---
name: audition-loudness-radar
title: "响度雷达历史与仪表刻度"
description: "在混音末端读取雷达扫描、瞬时响度环和真峰值。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["响度雷达计", "响度计", "真峰值"]
sources:
  - title: "如何在 Audition 中使用特殊效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/special-effects.html"
  - title: "调整响度以在文件之间进行匹配 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/match-loudness.html"
  - title: "在处理多轨会话时应用效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/applying-effects/applying-effects-multitrack-editor.html"
---

# 响度雷达历史与仪表刻度

雷达在播放时记录响度历史。匹配多个文件的响度需要另行调整增益。

1. 在**混音**轨道效果组的最后一个使用中的插槽选`特殊 > 响度雷达计`。要读取输出响度，采用推子后处理并保持后续增益不变。

2. 用 LUFS 或 LKFS 设**目标响度**。相对读数 +2 LU 表示高出目标两个响度单位。

![雷达速度 · 每圈时长 · 响度历史 · 电平随时间变化 · 真峰值 · 独立峰值读数](./assets/diagram.svg)

3. **雷达速度**决定每圈时长，**雷达分辨率**决定相邻圆环的响度差。增加每圈时长可查看更长的趋势。

4. 在外侧**瞬时响度**环观察短时变化。**EBU +9** 的范围比 **EBU +18** 窄。**真峰值电平**与节目响度分开读取。

5. 整段测量前重置仪表。需要线性历史图时选**响度计**，要处理渲染文件则用`窗口 > 匹配响度`。
