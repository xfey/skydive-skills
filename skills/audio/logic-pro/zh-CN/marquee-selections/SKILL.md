---
name: logic-pro-marquee-selections
title: "跨轨道选取框与局部编辑"
description: "跨轨道框选时间范围，排除个别轨道并沿选区两端拆分片段。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["选取框工具", "选取框标尺", "拆分"]
sources:
  - title: "Apple · Logic Pro · 选择片段的某些部分"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpf7c0ae21/mac"
  - title: "Apple · Logic Pro · 分配工具"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp5b365bf4/mac"
---

# 跨轨道选取框与局部编辑

选取框可以从片段内部开始或结束，也可以包含片段间的空白时间。

1. 在轨道区域的 Command 点按工具菜单中选“选取框”。按住 **⌘** 横向拖出时间范围，纵向扩展到其他轨道。

2. 频繁框选时启用 `Logic Pro > 设置 > 通用 > 编辑` 中的选取框工具点按区域。指针在片段下半部会变为选取框。

3. `显示 > 选取框标尺` 在标尺下增加一条区域。拖移可选择全部轨道的同一时间段，按住 **⇧** 点按轨道头可排除或恢复该轨道。

![跨不相邻轨道的选取框](./assets/diagram.svg)

4. 用指针点按选区内部或按 **⌥⌘T** 可在两端拆分。用指针按住 **⌥** 拖移则只拷贝选中的素材。

5. 显示自动化曲线后，垂直拖移框选的曲线段会建立边界点，将电平变化限制在选区内。
