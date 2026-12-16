---
name: audition-markers-export
title: "剪辑标记、会话标记与范围批量导出"
description: "指定标记归属，把波形中命名的范围分别导出为文件。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["标记", "提示", "子剪辑", "Cart Timer"]
sources:
  - title: "在 Audition 中使用标记 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/markers.html"
  - title: "Audition 中多轨的剪辑标记和会话标记 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/clip-markers-for-multitrack-in-audition.html"
  - title: "移除 CD 制作功能 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/introduction/removal-of-cd-authoring.html"
  - title: "了解默认键盘快捷键 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# 剪辑标记、会话标记与范围批量导出

点标记定位瞬间，范围标记提供导出音频所需的两个边界。

1. 打开`窗口 > 标记`。在多轨中选定剪辑后按 **M**，在播放头处创建剪辑标记。先取消选择剪辑则添加会话标记。重新混合或拉伸后的剪辑不支持剪辑标记。

2. 在波形中选定时间后按 **M**，或右键单击点标记选**转换为范围**。在面板中设置**开始**、**结束**或**时长**。

![M · 点标记 · 单个时间位置 · M · 选区 · 开始与结束 · 范围导出 · 01.wav    02.wav](./assets/diagram.svg)

3. 用**类型**区分提示点（Cue）、子剪辑（Subclip）边界和可用的广播 Cart Timer 计时信息。26.3 起取消 CD 曲目标记，旧标记转成提示点。

4. 按住 **⌘**（Ctrl）单击不相邻的范围。在波形的标记面板选择**将选定范围标记的音频导出到单独文件**。

5. 启用**在文件名中使用标记名称**，或指定**前缀**和**后缀起始数字**。统一设置**位置**、**格式**和**采样类型**。
