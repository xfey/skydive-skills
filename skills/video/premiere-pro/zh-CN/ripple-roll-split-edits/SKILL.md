---
name: premiere-pro-ripple-roll-split-edits
title: "波纹收紧停顿，再滚动做 J 剪切与 L 剪切"
description: "用同步锁定联动波纹修剪，再单独移动声音切点，让对白先入或延续。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["波纹编辑", "滚动编辑", "J 剪切", "L 剪切", "同步锁定"]
sources:
  - title: "在 Premiere Pro 中执行波纹编辑 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/trim-clips/perform-ripple-edits.html"
  - title: "在 Premiere Pro 中执行滚动编辑 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/trim-clips/perform-rolling-edits.html"
  - title: "在 Premiere Pro 中创建 J 剪切和 L 剪切 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/trim-clips/perform-j-cuts-and-l-cuts.html"
  - title: "在 Premiere 中使用同步锁定防止更改 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/change-clip-sequence/sync-lock-to-prevent-changes.html"
  - title: "PR2022剪辑与包装教程-我要自学网"
    url: "https://www.51zxw.net/List.aspx?cid=1020"
---

# 波纹收紧停顿，再滚动做 J 剪切与 L 剪切

V1、A1 上的两段声画已链接。先缩短总时长，再调两位说话人的衔接。

1. 给需要跟着移位的轨道开启**同步锁定**，保持**链接选择**开启。按 **B** 切换到**波纹编辑工具**，把前一段尾部向左拖 10 帧，删掉空白。
2. 后一镜整体提前 10 帧。若总时长须固定，改用**滚动编辑工具**（**N**）拖两镜交界处，一边加几帧，另一边就减几帧。

![同样左移，时长不同](./assets/ripple-roll.svg)

3. 做 **J 剪切**时保持 **N** 工具，按住 **Option**（Windows **Alt**）只把 A1 切点左拖 6 帧，让回答先在听者的画面下响起。
4. 做 **L 剪切**时从声画齐切处开始，把 A1 切点右滚 8 帧。画面先切到反应镜头，上一句仍在继续。
5. 若滚动提前停住，J 剪切查后段音频的头部余量，L 剪切查前段尾部余量。被延长的一侧须有录音可用。

![对白提前或延后切换](./assets/split.svg)
