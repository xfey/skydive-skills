---
name: fl-studio-controller-links
title: "控制器链接与反向映射"
description: "学习 MIDI CC，共用内部控制器并反向驱动第二个目标。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["链接到控制器", "MIDI CC", "映射公式", "移除冲突"]
sources:
  - title: "Image-Line · Linking External Controllers"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/automation_linking.htm"
  - title: "Image-Line · Automation Clips - Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist_automationclip.htm"
---

# 控制器链接与反向映射

1. 右键点击旋钮 >【链接到控制器】。第三方控件用【工具 > 上次调节 > 链接到控制器】。启用自动检测并移动 MIDI CC，学习端口、通道和编号。

2. 复用来源时，【移除冲突】会替换现有分配。要让同一 CC 控制更多目标，先取消该选项。增加平滑时间可减弱硬件分级跳变。

3. 软件调制可在内部控制器选择自动控制剪辑或插件输出。映射公式使用 Input 同向跟随，点击【接受】。

![控制器 → 两个目标 · 输入 Input → 0 → 1 · 1-Input → 1 → 0](./assets/diagram.svg)

4. 另一个旋钮链接相同来源，使用公式 1-Input。输入 20% 时第二个控件接收 80%。互补关系针对控件位置，各旋钮仍按自身刻度转换。

5. 多个剪辑目标也可用【自动控制剪辑编辑器 > 目标链接】，点击加号，依次移动目标，再点加号结束。选择单条链接的编辑功能调整映射。
