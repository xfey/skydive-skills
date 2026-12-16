---
name: reaper-midi-editor
title: "钢琴卷帘、音符长度与音阶吸附"
description: "在 MIDI 编辑器中分别控制音高范围和节奏位置。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["钢琴卷帘", "音阶吸附", "网格", "MIDI 编辑器"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 256"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=256"
  - title: "REAPER Videos · Snap to Key - MIDI"
    url: "https://www.reaper.fm/videos.php#dRN5NToxBlw"
---

# 钢琴卷帘、音符长度与音阶吸附

1. 选 `Insert > New MIDI item`，双击对象，选 `View > Mode: piano roll`。左侧键盘纵向表示音高，上方标尺表示音乐时间。

2. 在底部用 `Grid` 设置节奏间距，启用磁铁吸附。直拍、三连音或摇摆分度决定可吸附的位置。

3. 音符长度可跟随网格或另设数值。八分音符能从十六分网格起始，时值仍为八分。

![网格与 C 大调](./assets/diagram.svg)

4. 双击空白处插入音符，或拖动绘制时值。拖主体移动，拖两端改变长度，双击已有音符可删除。

5. 打开 `Key snap`，选择主音和音阶。选 C 大调时，新音符会吸附到白键。原有调外音保持原位。

6. 拖动右键框选多个音符。按 **⌘F2**（**Ctrl+F2**）打开 `Note Properties`，精确输入音高、位置、长度、力度或 MIDI 通道。
