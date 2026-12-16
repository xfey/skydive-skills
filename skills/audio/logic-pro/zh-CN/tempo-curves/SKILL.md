---
name: logic-pro-tempo-curves
title: "速度点与曲线变速"
description: "在速度事件之间设置加速或减速曲线，移除曲线时保留端点。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["速度轨道", "速度曲线", "速度列表"]
sources:
  - title: "Apple · Logic Pro · 添加和编辑速度点"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpd20f7149/mac"
  - title: "Apple · Logic Pro · 创建速度曲线"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpf7cb8542/mac"
---

# 速度点与曲线变速

速度点从其所在的音乐位置开始设定速度。曲线在两个点之间分布中间速度值。

1. 按 **G**，在 `轨道 > 全局轨道 > 配置全局轨道` 中打开“速度”。纵向拉高轨道可精细控制 BPM。

2. 用铅笔在变化的起点和终点添加速度点。要精确设值，按住 **⌃⌥⌘** 点按目标位置，输入 BPM 并按回车。

3. 上下拖动实心点改变速度，横向拖动改变事件位置。阶梯形变化会将原速度保持到下一事件。

![速度变化的时机](./assets/diagram.svg)

4. 上下拖动第二个事件上方或下方的空心点。弯曲斜坡可使速度变化集中在起点或终点附近。

5. 按住 **⇧** 连按速度轨道，在速度列表查看中间事件。用指针连按空心点可只移除曲线。
