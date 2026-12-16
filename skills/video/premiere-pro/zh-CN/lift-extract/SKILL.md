---
name: premiere-pro-lift-extract
title: "提升与提取：标记范围、间隙与波纹移除"
description: "跨目标轨道移除序列区间，选择保留时间或合拢间隙。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["提升", "提取", "波纹删除", "轨道定位"]
sources:
  - title: "在 Premiere Pro 中提取和粘贴帧"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/change-clip-sequence/lift-and-paste-frames.html"
  - title: "在 Premiere 中从序列中删除片段"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/change-clip-sequence/remove-clips-from-a-sequence.html"
  - title: "Premiere 键盘快捷键"
    url: "https://helpx.adobe.com/cn/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# 提升与提取：标记范围、间隙与波纹移除

两个命令都将标记区间的素材放入剪贴板，区别在于如何处理后续剪辑。

1. 按 **Shift+3** 切到时间轴，定位要移除素材的轨道。按 **I**、**O** 标出包含在区间内的首末帧。

2. 选**序列 > 提升**（**;**）留下间隙。后续剪辑保持原时间码，下层未处理的画面可能透出。

3. 选**序列 > 提取**（**'**）合拢区间。移位前查看其他轨道的**同步锁定**及轨道锁。

![移除中间标记范围](./assets/controls.svg)

4. 移动播放头，按 **Cmd+V**（Windows **Ctrl+V**）粘贴移除的区间。**编辑 > 粘贴插入**可先腾出空间。

5. 按 **Option+X**（Windows **Ctrl+Shift+X**）清除入出点。处理选中的整段剪辑或间隙时可直接用**编辑 > 波纹删除**。
