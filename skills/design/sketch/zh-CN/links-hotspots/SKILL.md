---
name: sketch-links-hotspots
title: "链接、热区与返回导航"
description: "选择可见触发层或隐形热区，区分历史返回与画布顺序。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["链接", "热区", "上一帧", "返回", "目标画板"]
sources:
  - title: "Adding Links"
    url: "https://www.sketch.com/docs/prototyping/adding-links/"
  - title: "Adding Hotspots"
    url: "https://www.sketch.com/docs/prototyping/adding-hotspots/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# 链接、热区与返回导航

用 **Prototype → Interaction → Create Interaction**（I）。旧资料区分 Link（W）与 Hotspot（H），现版由选区决定创建哪种交互。

- 创建链接时先选触发层或框架，按 **I** 拖连线，再点目标框架（旧称 Artboard）。目标可在其他页面。

- 创建热区先按 **⌃Esc** 清空选区，按 **I** 拖出点击范围。也可选现有链接点 **Prototype → Navigate → Create Hotspot layer**。

![两条路径通往同一目标，返回时回到实际来源](./assets/links-hotspots.svg)

- 在 **Inspector → Prototype → Target** 选 **Previous Frame** 回到实际来源。**None** 暂停链接。嵌套热区可在各实例指定不同目标。

- **Prototype → Interaction → Link to Previous Frame** 按布局顺序找上一屏。**Auto Link to Right Frame** 跟随相邻框架变化。顺序取决于 **Settings → Layers → Frame Export**。

- 拖连线可改目标。**Prototype → Remove Interaction** 删除所选链接，**Remove All Interactions** 还会清除子层交互。
