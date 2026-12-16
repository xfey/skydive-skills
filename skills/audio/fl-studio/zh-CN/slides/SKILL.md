---
name: fl-studio-slides
title: "滑音音符与连滑音"
description: "设置滑音时长，用音符颜色隔离声部，并控制第三方乐器弯音。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["滑音音符", "连滑音", "弯音"]
sources:
  - title: "Image-Line · Piano roll"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll.htm"
  - title: "Image-Line · Keyboard & Mouse Shortcuts"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/basics_shortcuts.htm"
---

# 滑音音符与连滑音

1. 选中支持滑音的原生乐器按 **F7**。先画一个普通长音，按 **S** 在目标音高画带三角标记的滑音，与长音重叠。

2. 滑音本身不发声。左边缘开始弯音，右边缘到达目标。把发声长音延伸到右边缘之后即可保持新音高。

3. 用相同颜色指定受控声部组。同色和弦以最高音计算位移，其他声部移动相同音程。

![持续音 → 发声起点 · 滑音 · S → 按时长滑动 · 连滑 · O → 短促过渡](./assets/diagram.svg)

4. 再按 **S** 恢复普通音符。按 **O** 切换连滑音，使前一音高快速过渡到带标记的发声音符。

5. VST/AU 乐器可自动控制通道音高，让插件封装器与合成器的弯音范围使用相同半音数。曲线回到中点恢复原音高。
