---
name: reaper-fx-containers
title: "效果容器、嵌套链与干湿比"
description: "把串并联组合当作一个效果处理，并映射需要控制的内部参数。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["效果容器", "并行效果", "干湿比", "参数映射"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 344"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=344"
  - title: "REAPER Videos · FX Containers & Parallel Routing"
    url: "https://www.reaper.fm/videos.php#cX5Cq_Roa9E"
---

# 效果容器、嵌套链与干湿比

1. 在轨道点 `FX > Add`，搜索 `Container` 并双击。选中容器可显示内部效果列表。

2. 在内部列表添加插件，默认从上到下串联处理。外层列表决定整个容器在轨道效果链中的位置。

3. 要在内部并行，右键点第二个子插件，选 `Run selected FX in parallel with previous FX`。嵌套容器可让各分支各自串联多个效果。

![容器湿声设为 70%](./assets/diagram.svg)

4. 选外层容器自身的湿声旋钮。0% 为输入直通，100% 为内部处理结果。各子插件的干湿比例仍在内部生效。

5. 点容器输入输出按钮查看 `Container channels` 和引脚映射。内部用不同通道对时，把各路输出接回父链读取的通道。

6. 调整子插件参数，选 `Param > Map to container parameter`。在轨道包络列表中为映射到容器层的参数设置自动化。
