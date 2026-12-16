---
name: keynote-build-order
title: "构件顺序的时序、分组与延迟"
description: "让效果由点按、过渡、上一构件的开始或结束触发。"
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["构件顺序", "与构件一起", "在构件之后", "延迟"]
sources:
  - title: "在 Mac 上的 Keynote 讲演中更改构件的顺序和时序 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tan3ad5f8d82/mac"
  - title: "在 Mac 上的 Keynote 讲演中对幻灯片上的对象进行动画处理 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tanf96d92cb6/mac"
---

# 构件顺序的时序、分组与延迟

让效果由点按、过渡、上一构件的开始或结束触发。

1. 选中幻灯片，点按**动画效果**底部的**构件顺序**。点按页面对象可让对应行呈蓝色，拖移行可排序。

2. 选中一行，打开**起始**。**过渡之后**让首个构件在换页过渡结束后启动。每项**在点按时**各需点按一次。

3. **与构件 [编号] 一起**和前一构件同时启动。若相邻效果无法并行，该选项不可用。

![在点按时（分别触发），与构件一起（同时开始），在构件之后（结束后延迟）](./assets/diagram.svg)

4. **在构件 [编号] 之后**等前项完成。前项持续 1.2 秒，后项**延迟** 0.3 秒，则两项起始时刻相差 1.5 秒。

5. 将一个构件直接拖到另一个上面可合组并自动接续播放。按住 ⌘ 点按多行可批量更改时序。
