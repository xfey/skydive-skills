---
name: premiere-pro-auto-reframe-vertical
title: "自动重构：目标长宽比、运动跟踪与重构偏移"
description: "按新画幅生成序列，用偏移关键帧微调取景或手动重建路径。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["自动重构", "长宽比", "重构偏移", "运动跟踪"]
sources:
  - title: "在 Premiere 中为序列添加自动重构效果 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/commonly-used-effects/add-auto-reframe-effect-to-a-sequence.html"
  - title: "在 Premiere 中为视频剪辑添加自动重构效果 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/commonly-used-effects/add-auto-reframe-effect-to-a-clip.html"
---

# 自动重构：目标长宽比、运动跟踪与重构偏移

序列级自动重构会生成副本。只处理单个剪辑时，按 **Shift+7** 在**效果**中搜索**自动重构**并拖到剪辑上。

1. 在**项目**面板选中序列，执行**序列 > 自动重构序列**。在**目标长宽比**中选预设或自定义比例，在**分辨率**指定像素尺寸。

2. **运动跟踪 > 减慢动作**适合小幅运动，生成的关键帧较少。**默认**适合中等运动，**快速运动**用更密的关键帧跟随突变。

![跟踪预设与关键帧密度](./assets/tracking.svg)

3. 已有复杂运动关键帧或变速时启用**剪辑嵌套**。叠化需要头尾余量，嵌套后检查衔接，简单剪辑也可不嵌套。

4. 选重构后的剪辑，按 **Shift+5** 在**效果控件**展开**自动重构**。在漂移前后给**重构偏移**打关键帧，相对生成路径移动取景框。

5. 启用**覆盖生成的路径**，用**调整位置**手动控制构图。图形若需独立边距，在**属性**中另调位置。

![在新画幅内修正偏移](./assets/before-after.png)
