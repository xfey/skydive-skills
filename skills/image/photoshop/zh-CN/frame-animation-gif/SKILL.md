---
name: photoshop-frame-animation-gif
title: "时间轴帧动画、过渡补帧与 GIF 循环时长"
description: "插值图层属性，设定帧延迟，避免重复端点并计算循环时长。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [帧动画, 过渡, GIF, 时间轴, 循环]
sources:
  - title: "在 Photoshop 中创建基于帧的动画 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/add-video-and-animation/create-animation-frames/create-frame-based-animations.html"
  - title: "在 Photoshop 中使用过渡命令创建帧 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/add-video-and-animation/create-animation-frames/create-frames-using-tweening.html"
  - title: "在 Photoshop 帧动画中设置延迟时间 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/add-video-and-animation/create-animation-frames/specify-a-delay-time-in-frame-animations.html"
  - title: "在 Photoshop 中增强动画帧 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/save-and-export/export-files-to-different-formats/enhance-animation-frames.html"
---

# 时间轴帧动画、过渡补帧与 GIF 循环时长

每帧记录图层状态。循环时长为各帧延迟之和。**N** 帧采用相同延迟 **d** 时，一轮时长为 **N × d**。

1. 打开 `窗口 > 时间轴`，在中央菜单选 **创建帧动画** 并点按钮。需要独立变化的元素分层放置。
2. 点 **复制所选帧**。在第二帧修改 **位置、不透明度** 或图层效果。选中相邻两帧，点 **过渡**。
3. 设 **添加帧数**，选 **所有图层** 或 **所选图层**，只勾选需要插值的属性。回程单选末帧，设 **过渡对象 > 第一帧**。

![逐帧位置，第 1–7 帧，第 7–12 帧，回到第 1 帧](./assets/diagram.svg)

4. 两个端点之间往返各补 **5** 帧，共 **12** 帧。全选帧并设延迟 **0.08 秒**，每轮 **0.96 秒**。循环选 **永远** 可持续播放。
5. 选 `文件 > 导出 > 存储为 Web 所用格式（旧版）`。格式选 **GIF**，纯色图形先试 **32 色**，预览循环后存储。

![循环时长，端点，过渡帧，一轮](./assets/settings.svg)
