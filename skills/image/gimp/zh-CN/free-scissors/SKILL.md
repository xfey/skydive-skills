---
name: gimp-free-scissors
title: "自由选择与剪刀吸边"
description: "混用手绘和折线轮廓，或让线段吸附高反差边缘。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["自由选择", "剪刀选择", "边缘检测", "折线", "选区路径"]
sources:
  - title: "GIMP 3.0 — Free Selection (Lasso)"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-free-select.html"
  - title: "GIMP 3.0 — Scissors Select"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-iscissors.html"
---

# 自由选择与剪刀吸边

自由选择跟随指针，剪刀选择会估算相邻控制点之间的边界。

`工具 > 选择工具 > 自由选择`，快捷键 **F**

1. 单击画直线段，拖动画自由线段，同一轮廓内可交替使用。
2. 按 **Backspace** 撤掉上一段。点起点闭合，按 **Enter** 提交。
3. 边缘反差明显时切到`工具 > 选择工具 > 剪刀选择`（**I**）。急转处加密锚点。

![折线 · 吸附边缘 · 补充锚点](./assets/diagram.svg)

4. 放置点时按住 **Shift** 可跳过自动吸附。在线段偏离处单击补点。
5. 回到首个锚点闭合，再点内部转为选区。需要长期编辑轮廓时使用路径。
