---
name: premiere-pro-three-point-overwrite
title: "三点编辑：倒推入点、覆盖与插入"
description: "在源和序列上设三个入出点，依据时长及包含末帧的计数规则求第四点。"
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

# 三点编辑：倒推入点、覆盖与插入

在一个监视器设入点和出点，另一个只设一点。成对标记决定时长，单点固定开始或结束位置。

1. 在**源监视器**按 **I**、**O** 定范围。用时间轴最左列修补各分量。只写画面时，把源 **V1** 拖到目标视频轨，关闭音频修补。

2. 切到时间轴，按 **Option+X**（Windows **Ctrl+Shift+X**）清除旧入出点，在要替换的末帧按 **O**。

![从包含末帧的出点倒推](./assets/backtime.svg)

3. 按 **.** 执行**覆盖**。序列入点 = 出点 − 帧数 + 1。25 fps 下，50 帧素材若结束于 00:00:09:24，就从 00:00:08:00 开始。

4. 要固定起点，重新清除序列标记范围，只设 **I**。若后续镜头需要顺延，按 **,** 执行**插入**，并开启联动轨道的**同步锁定**。

5. 若要填满指定序列区间，设好序列入出点，源只设入点或出点。清除多余的第四点可避免时长冲突。

![同一位置覆盖与插入](./assets/patch.svg)
