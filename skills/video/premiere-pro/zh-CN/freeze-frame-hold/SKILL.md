---
name: premiere-pro-freeze-frame-hold
title: "在动作中间定格一帧，再接回原镜头"
description: "用时间重映射控制镜头内定格时长，区分局部暂停与整段帧保持。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["定格", "时间重映射", "帧保持", "标注"]
sources:
  - title: "使用 Premiere 中的时间重映射冻结片段中的帧 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/organize-media/file-organization/freeze-a-frame-for-a-portion-of-a-clip-using-time-remapping.html"
  - title: "在 Premiere 中冻结视频帧 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/change-clip-speed/freeze-a-video-frame-for-the-duration-of-a-clip.html"
  - title: "在 Premiere 中使用时间重映射更改剪辑速度 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/change-clip-speed/change-clip-speed-and-duration-using-time-remapping.html"
  - title: "Slow Motion, Speed Ramps and Freeze Frames | Premiere Pro Tutorial — Premiere Gal"
    url: "https://premieregal.com/blog/2018/3/28/slow-motion-speed-ramps-and-freeze-frames-premiere-pro-tutorial"
---

# 在动作中间定格一帧，再接回原镜头

产品转到正面时停 12 帧供观众读标签，然后从同一角度继续转动。

1. 拉高视频轨，右键选**显示剪辑关键帧 > 时间重映射 > 速度**。用 **← / →** 找到标签清晰的一帧。
2. 在速度线上按住 **Cmd** 单击（Windows **Ctrl** 单击）。下拖关键帧到 **0%**，按住 **Option+Cmd**（Windows **Alt+Ctrl**）向右拖该速度关键帧，建立定格区。

![速度为零时保持同一源帧](./assets/hold.svg)

3. 将 **0%** 区间调到 12 帧宽。在 24 fps 下相当于停半秒，两侧速度线仍为 **100%**。
4. 让 V2 标签覆盖水平定格区。逐帧越过末端，若后半段动作被截短，给尾部腾出空间再延长出点。同期声另行处理。
5. 若整段插镜都要静止，先把所需帧设为素材入点，选**剪辑 > 视频选项 > 帧保持选项**，指定保持在**入点**。

![标注覆盖定格区](./assets/label.svg)
