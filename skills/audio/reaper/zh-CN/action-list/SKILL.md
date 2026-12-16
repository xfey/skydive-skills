---
name: reaper-action-list
title: "动作列表分区与快捷键作用域"
description: "按名称或按键查找动作，指定快捷键在哪个窗口生效。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["动作列表", "作用域", "快捷键", "全局"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 299"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=299"
  - title: "REAPER Videos · Multiple Main Keyboard Sections"
    url: "https://www.reaper.fm/videos.php#tT7sjrBlcVA"
---

# 动作列表分区与快捷键作用域

1. 按 **?** 或选 `Actions > Show action list…`。搜索前先选 `Section`。各分区的动作和快捷键分配相互独立。

2. 轨道和编排对象选 `Main`，钢琴卷帘事件选 `MIDI Editor`，试听与插入媒体选 `Media Explorer`。

3. 在 `Filter` 输入有辨识度的关键词。选中结果点 `Run` 执行。用 `Find shortcut…` 可反查按键当前绑定的命令。

![焦点决定动作分区](./assets/diagram.svg)

4. 在 `Shortcuts for selected action` 下点 `Add…`，按所需组合键。若有冲突提示，先看清将被替换的分区绑定。

5. 普通作用域随焦点生效。`Global` 可覆盖其他分区，`Global + text fields` 在输入文字时也会拦截按键。

6. 选中某个按键分配并点 `Delete`，即可解除单个绑定。用 `Import/export` 将快捷键与自定义动作保存为 `.ReaperKeyMap`。
