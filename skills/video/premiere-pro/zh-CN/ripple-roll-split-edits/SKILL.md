---
name: premiere-pro-ripple-roll-split-edits
title: "波纹与滚动编辑：同步锁定、J 剪切与 L 剪切"
description: "修剪单侧并联动后续素材，或滚动共用边界使声画切点错开。"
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

# 波纹与滚动编辑：同步锁定、J 剪切与 L 剪切

波纹编辑改变一侧剪辑时长，滚动编辑在相邻剪辑间分配帧数，保持两段合计时长。

1. 给需要联动的轨道开启**同步锁定**。**链接选择**控制是否同时选中关联声画。需保持不动的轨道可锁定。

2. 用**波纹编辑工具**（**B**）拖动单侧，后续素材随修剪量移动。用**滚动编辑工具**（**N**）拖共用切点，一侧延长，另一侧等量缩短。

![同样左移，时长不同](./assets/ripple-roll.svg)

3. 做 **J 剪切**时，启用 **N**，按住 **Option**（Windows **Alt**）只向左拖音频切点，后段声音先于画面进入。

4. 做 **L 剪切**时，从声画齐切处只向右滚动音频切点。画面切换后，前段声音继续播放。

5. 若滚动提前停住，J 剪切查后段音频的头部余量，L 剪切查前段尾部余量。被延长的一侧须有录音可用。

![对白提前或延后切换](./assets/split.svg)
