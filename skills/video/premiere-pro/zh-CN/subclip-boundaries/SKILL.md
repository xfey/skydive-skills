---
name: premiere-pro-subclip-boundaries
title: "子剪辑：源边界与修剪限制"
description: "创建可复用源区间，控制修剪余量并修改子剪辑的媒体起止时间。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["子剪辑", "源素材", "修剪限制", "余量"]
sources:
  - title: "在 Premiere Pro 中创建子片段"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/intro-to-editing/create-a-subclip-from-the-project-panel.html"
  - title: "在 Premiere Pro 中从“时间轴”创建子剪辑"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/intro-to-editing/create-a-subclip-from-the-timeline.html"
  - title: "在 Premiere 中调整媒体开始和结束时间"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/intro-to-editing/adjust-media-start-and-end-times-of-subclip.html"
  - title: "在 Premiere 中将子片段转化为来源片段"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/intro-to-editing/convert-subclip-to-master-clip.html"
---

# 子剪辑：源边界与修剪限制

子剪辑是指向原文件某个区间的命名项目项，不生成新媒体文件。

1. 在**源监视器**用 **I / O** 定范围，至少一端落在源素材内部。按 **Cmd+U**（Windows **Ctrl+U**）执行**剪辑 > 制作子剪辑**。

2. 命名后勾选**将修剪限制为子剪辑边界**可锁定范围。取消后，修剪可越过标记区间，最远到原片边界。

3. 使用时间轴现成范围时，按住 **Cmd**（Windows **Ctrl**）把已修剪剪辑拖入项目素材箱，或右键选**制作子剪辑**。

![子剪辑边界外的源余量](./assets/controls.svg)

4. 在**项目**中选中子剪辑，执行**剪辑 > 编辑子剪辑**，修改起止时间码。向内收缩时不能排除序列已使用的帧。

5. 在**编辑子剪辑**中选**转换为母剪辑**可取消子剪辑身份，项目项仍引用原媒体。
