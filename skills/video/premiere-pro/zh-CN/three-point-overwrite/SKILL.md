---
name: premiere-pro-three-point-overwrite
title: "用三点编辑倒推空镜入点，保留对白"
description: "只把源画面修补到 V2，用序列落点和素材出点倒推空镜位置。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["三点编辑", "源修补", "覆盖", "倒推", "插入"]
sources:
  - title: "在 Premiere 中使用源修补将媒体添加到时间线 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/intro-to-editing/add-media-to-the-timeline-using-source-patching.html"
  - title: "在 Premiere 中使用轨道定位 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/intro-to-editing/work-with-clips-on-the-timeline-using-track-targeting.html"
  - title: "Premiere 键盘快捷键 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html"
  - title: "Premiere2026系统教程-我要自学网"
    url: "https://www.51zxw.net/List.aspx?cid=1583"
  - title: "Premiere进阶视频教程-我要自学网"
    url: "https://www.51zxw.net/List.aspx?cid=362"
---

# 用三点编辑倒推空镜入点，保留对白

一句话收尾时恰好结束两秒空镜。25 fps 序列中，出点是选区内可见的第 50 帧。

1. 在**源监视器**打开空镜，按 **I** 和 **O** 框出 50 帧。在时间轴将最左列源 **V1** 拖到 **V2**，关闭源 **A1**。
2. 切到序列，按 **Option+X**（Windows **Ctrl+Shift+X**）清除旧入出点。停在最后一个字的末帧，只按 **O**。

![从包含末帧的出点倒推](./assets/backtime.svg)

3. 按 **.** 执行**覆盖**。Premiere 倒推序列入点。若出点是 00:00:09:24，首帧就落在 00:00:08:00。
4. 要固定起点，重新清除序列标记范围，只设 **I**。若后续镜头需要顺延，按 **,** 执行**插入**，并开启联动轨道的**同步锁定**。
5. 想调出空镜的对应源帧，定位 V2 后按 **F**。轨道定位决定**匹配帧**查哪条轨道，源修补决定新画面和声音写到哪里。

![同一位置覆盖与插入](./assets/patch.svg)
