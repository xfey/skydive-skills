---
name: premiere-pro-auto-reframe-vertical
title: "横版自动重构为竖版并修正跟踪跳动"
description: "生成 9:16 序列，保留已有运动，并修复跟踪中途换人的镜头。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["自动重构", "9:16", "竖屏", "运动跟踪"]
sources:
  - title: "在 Premiere 中为序列添加自动重构效果 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/commonly-used-effects/add-auto-reframe-effect-to-a-sequence.html"
  - title: "在 Premiere 中为视频剪辑添加自动重构效果 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/commonly-used-effects/add-auto-reframe-effect-to-a-clip.html"
---

# 横版自动重构为竖版并修正跟踪跳动

将 1920 × 1080 采访改成竖版。保留横版序列，在生成的副本里逐镜修正。

1. 在**项目**选中序列，执行**序列 > 自动重构序列**，命名副本，**目标长宽比**选竖屏 **9:16**。
2. 坐姿采访选**运动跟踪 > 减慢动作**。运动赛事选**快速运动**。若交付要求 1080 × 1920，另查生成序列的分辨率。

![运动幅度决定关键帧密度](./assets/tracking.svg)

3. 已有复杂运动关键帧或变速时启用**剪辑嵌套**。叠化需要头尾余量，嵌套后检查衔接，简单剪辑也可不嵌套。
4. 在新序列选跟错的镜头，按 **Shift+5**。展开**自动重构**，在误摇前后给**重构偏移**打关键帧，让说话人保持居中。
5. 整条路径都不合适时启用**覆盖生成的路径**，用**调整位置**重新构图。在**属性**里单独移标题，使文字避开竖屏边缘。

![把人脸移回竖屏取景框](./assets/before-after.png)
