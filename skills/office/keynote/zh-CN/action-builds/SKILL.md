---
name: keynote-action-builds
title: "同一对象的构件出现、动作与构件消失"
description: "在同一页内安排对象入场、同步变换及退场。"
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["构件出现", "动作", "构件消失", "添加动作"]
sources:
  - title: "在 Mac 上的 Keynote 讲演中使对象以动画方式移到幻灯片上或移出幻灯片 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tan72234bb6/mac"
  - title: "在 Mac 上的 Keynote 讲演中对幻灯片上的对象进行动画处理 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tanf96d92cb6/mac"
  - title: "在 Mac 上的 Keynote 讲演中更改构件的顺序和时序 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tan3ad5f8d82/mac"
  - title: "教你5步快速制作移动动效 · 优设"
    url: "https://www.uisdc.com/sketch-keynote-design-animation"
---

# 同一对象的构件出现、动作与构件消失

在同一页内安排对象入场、同步变换及退场。

1. 选中对象，在`动画效果 > 构件出现 > 添加效果`中设置入场。在**构件消失**标签中单独指定退场。

2. 在`动作 > 添加效果`中选**旋转**，指定方向、**角度**和**旋转**次数。动作作用于已在页面上的对象。

3. 点按**添加动作**或对象下方红色菱形。添加**缩放**指定最终大小，或用**不透明度**指定最终可见程度。

![构件出现（入场），动作（旋转与缩放），构件消失（退场）](./assets/diagram.svg)

4. 在**构件顺序**中将两个基本动作相邻排列，第二项选**与构件 [编号] 一起**即可同步变换。弹跳等加重效果需单独播放。

5. 选中一行按 Delete 可移除单个效果。`更改 > 无`清除当前动画标签下的效果。
