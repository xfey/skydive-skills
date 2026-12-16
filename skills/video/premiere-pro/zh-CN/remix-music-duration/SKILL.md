---
name: premiere-pro-remix-music-duration
title: "Remix 工具：目标持续时间、片段与变体"
description: "按节拍重排音乐，控制接缝密度以及旋律或和声匹配倾向。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["Remix", "合成工具", "配乐", "片段", "变体"]
sources:
  - title: "在 Premiere 中使用 AI 重新混音 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/apply-audio-effects/remix-audio-in-premiere.html"
  - title: "在 Premiere 中使用合成 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/apply-audio-effects/remix-in-premiere.html"
---

# Remix 工具：目标持续时间、片段与变体

合成工具分析节拍，以原速交叉淡化相容的乐段，优先保留剪辑开头和结尾。

1. 在**窗口 > 基本声音**中将所选剪辑标记为**音乐**。启用**持续时间 > 合成**，输入**目标持续时间**。

2. 也可长按工具栏的**波纹编辑工具**，选择**合成工具**（Remix），拖剪辑边缘缩短或延长音乐。锯齿线标出自动接缝。

![原始乐段与重新组合的乐段](./assets/arrangement.svg)

3. 调低**片段**可减少剪切，保留较长乐句。调高则允许更多剪切和交叉淡化，适合编排复杂的音乐。

4. **变体**改变旋律与和声的匹配侧重。Remix 将人声作为音乐元素，跨锯齿线试听可发现歌词错接。

5. 节拍对齐后，实际时长通常与目标相差约一秒以内。需固定内部同步点时，在该处按 **Cmd+K**（Windows **Ctrl+K**）分割，两侧分别合成。

![剪切密度与备选接缝](./assets/joins.svg)
