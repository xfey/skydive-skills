---
name: capture-one-ratings-filters
title: "星级、颜色标签与组合筛选"
description: "星级表示等级，颜色标签可独立表示状态，两者能叠加筛选。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["评级", "颜色标签", "筛选器", "自动前进", "Rating", "Color Tag", "Filters", "Select Next When"]
sources:
  - title: "Rating and tagging"
    url: "https://support.captureone.com/hc/en-us/articles/360002743718-Rating-and-tagging"
  - title: "Refining searches by combining criteria in the Filters tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002524637-Refining-searches-by-combining-criteria-in-the-Filters-tool"
  - title: "Create a Smart Album"
    url: "https://support.captureone.com/hc/en-us/articles/360002526218-Create-a-Smart-Album"
---

# 星级、颜色标签与组合筛选

星级表示等级，颜色标签可独立表示状态，两者能叠加筛选。

1. 逐张选片时关闭**图像 > 编辑所有选定项**。按 **1–5** 评星，按 **0** 清除。点缩略图下方标签指定颜色。

2. 在**选择 > 在以下情况下选择下一张**中选**星级评分**或**颜色标记**。两项都要设时，用最后一项触发前进。

![评级 (四星或五星) · 颜色标签 (绿色) · 全部匹配 (同时满足两条规则)](./assets/controls.svg)

3. 在**库 > 筛选器**点选星级及颜色。选择**结果匹配所有条件**取交集，关闭则取两组并集。同组内两个值始终按“或”匹配。

4. 需长期保留条件时，新建**智能相册**，设星级大于等于四且颜色标签为绿色。五星绿色变体也会入选。
