---
name: power-bi-sync-slicers
title: "同步切片器与页面可见性"
description: "独立设置哪些页共享选择、哪些页显示控件。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["同步切片器", "可见性", "页面筛选器"]
sources:
  - title: "Power BI中的切片器概述 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/visuals/power-bi-visualization-slicers"
---

# 同步切片器与页面可见性

同步传递筛选状态，可见性决定各页是否显示切片器。

1. 在源页选切片器，打开**视图 → 同步切片器**。窗格按当前选择列出各页。

2. 在源页和需要共享选择的各页勾选**同步**。任一同步页更改选择都会传给其他同步页。

![跨页共享选择](./assets/controls.svg)

3. 勾选**可见**即可显示控件。保持同步但取消可见，可在不显示切片器的页上应用筛选。

4. 独立页面取消同步。若仍有本地切片器，需单独清除原有选择。

5. 将不同切片器放入同名组后，可分别同步字段更改和筛选器更改。位置与尺寸仍按页设置。
