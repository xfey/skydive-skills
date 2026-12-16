---
name: sketch-measure-guides
title: "标尺参考线与间距测量"
description: "以最近的框架为基准测量图层间距和文字基线，按方向清除参考线。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["标尺", "参考线", "测距", "基线"]
sources:
  - title: "The Canvas"
    url: "https://www.sketch.com/docs/interface-and-settings/the-mac-app-interface/the-canvas/"
  - title: "Frames"
    url: "https://www.sketch.com/docs/designing/frames/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# 标尺参考线与间距测量

用 **View → Canvas → Show Rulers**（⌃R）显示标尺。点上方标尺添加垂直参考线，点左侧标尺添加水平参考线。

- 选中图层后，标尺会高亮它的范围。在嵌套框架内，原点随选择切换到最近一级框架的左上角。

- 保持选中，按住 **⌥** 悬停到另一个图层读距离。悬停时别点击，以免改变测量起点。

![两层边缘的距离与文本框内的基线](./assets/measure-guides.svg)

- 对文字目标按住 **⌃⌥** 悬停，测到基线或大写字母顶线，排除字形到文本框边缘的留白。

- 在标尺内拖动标记可移动参考线。将垂直线拖到窗口左右边缘、水平线拖到上下边缘即可删除。

- 右键点标尺，选 **Remove Vertical Guides** 或 **Remove Horizontal Guides** 批量清除。只想暂时隐藏参考线时按 **⌃R**。
