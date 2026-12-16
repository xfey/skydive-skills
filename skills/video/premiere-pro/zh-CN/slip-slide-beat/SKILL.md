---
name: premiere-pro-slip-slide-beat
title: "用外滑对齐动作节拍，用内滑移动整镜"
description: "借助四帧预览，分别调整镜头内部取帧和两侧剪辑点。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["外滑", "内滑", "卡点", "精修", "余量"]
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

# 用外滑对齐动作节拍，用内滑移动整镜

连续镜头 A、B、C 下方是一条锁定的音乐轨，中间镜头 B 长 24 帧。

1. 取消选择剪辑，在序列节拍处按 **M** 标记。若 B 中的击掌晚了 3 帧而切点正确，选**外滑工具（Y）**。
2. 向左拖 B，直到源入出点都增加 3 帧，例如从 100–123 换成 103–126。在**节目监视器**查看 B 新的首尾帧。

![外滑改变源取帧范围](./assets/slip.svg)

3. 松开后对照标记看击掌帧，A、C 与 B 的切点保持原位。若已滑到源素材末尾，需缩短 B 或换更长的素材。
4. 若动作和首尾帧都正确，只需让 B 晚些出现，改选**内滑工具（U）**。把 B 向右拖 4 帧，观察 A 的新出点和 C 的新入点。
5. 逐帧右移按 **Option+.**（Windows **Alt+.**），左移按 **Option+,**（Windows **Alt+,**）。右移会延长 A、缩短 C。

![内滑改变两侧镜头时长](./assets/slide.svg)
