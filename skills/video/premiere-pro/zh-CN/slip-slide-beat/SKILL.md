---
name: premiere-pro-slip-slide-beat
title: "外滑与内滑：源范围、相邻剪辑修剪与逐帧微调"
description: "通过四帧预览调整剪辑的源取帧范围或在相邻剪辑间的位置。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["外滑", "内滑", "四帧预览", "余量"]
sources:
  - title: "在 Premiere Pro 中执行滑移编辑 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/trim-clips/perform-slip-edits.html"
  - title: "在 Premiere Pro 中执行滑动编辑 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/trim-clips/perform-slide-edits.html"
  - title: "Premiere 键盘快捷键 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html"
  - title: "PR2022剪辑与包装教程-我要自学网"
    url: "https://www.51zxw.net/List.aspx?cid=1020"
---

# 外滑与内滑：源范围、相邻剪辑修剪与逐帧微调

两种工具均保留所选剪辑的时长。外滑固定时间轴边界，内滑固定源帧范围。

1. 选**外滑工具**（**Y**）水平拖动剪辑，源入点与出点等量偏移，范围受头尾余量限制。

2. 在**节目监视器**对照变化的首尾帧与固定的相邻帧。从 100–123 变到 103–126 时，源取帧范围后移三帧。

![外滑改变源取帧范围](./assets/slip.svg)

3. 按 **Option+Cmd+← / →**（Windows **Alt+Ctrl+← / →**）逐帧外滑选区。加按 **Shift** 每次移动五帧。

4. 选**内滑工具**（**U**），在相邻剪辑间拖动。预览显示前段出点与后段入点的变化，延长的一侧需要源帧余量。

5. 逐帧右移按 **Option+.**（Windows **Alt+.**），左移按 **Option+,**（Windows **Alt+,**）。右移会延长 A、缩短 C。

![内滑改变两侧镜头时长](./assets/slide.svg)
