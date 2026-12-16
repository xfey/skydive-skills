---
name: premiere-pro-multicam-interview
title: "多机位采访同步切换画面并保留主麦"
description: "按共同音频同步机位，边播边切，再用滚动编辑修正切换时机，保持对白连续。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["多机位", "音频同步", "采访", "滚动编辑"]
sources:
  - title: "在 Premiere 中创建多机位源序列 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/set-up-multi-camera-sequences-for-editing/create-a-multi-camera-source-sequence.html"
  - title: "在 Premiere Pro 中创建和编辑多机位序列 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/set-up-multi-camera-sequences-for-editing/create-and-edit-a-multi-camera-target-sequence.html"
  - title: "How to Edit and Color Grade Multi-Camera Video Edits in Adobe Premiere Pro — Premiere Gal"
    url: "https://premieregal.com/blog/2020/1/28/how-to-color-grade-multi-camera-video-edits-in-adobe-premiere-pro"
  - title: "PR2022剪辑与包装教程-我要自学网"
    url: "https://www.51zxw.net/List.aspx?cid=1020"
---

# 多机位采访同步切换画面并保留主麦

机位 1 录领夹麦，机位 2 的机头声只参与同步，成片中保持静音。

1. 在**项目**中选两条素材，选**剪辑 > 创建多机位源序列**。同步选**音频**，指定录到同一次击掌的声道。已同步时码的相机可选**时间码**。
2. 音频序列设置选**摄像机 1**。在时间轴中打开生成的源序列，确认未静音的是领夹麦，两机击掌帧对齐。

![按同一击掌对齐](./assets/sync.svg)

3. 在**项目**中右键多机位源序列，选**从片段新建序列**。在**节目监视器 > 按钮编辑器（+）**添加并启用**切换多机位视图**。
4. 按**空格键**播放，说话人切换时按主键盘的 **1** 或 **2**。停止后在目标序列查看切点。
5. 换错机位时暂停，选中该段并点另一个机位。若切晚了 6 帧，按 **N** 将画面切点向左滚动 6 帧。

![机位切换提前 6 帧](./assets/angle-roll.svg)
