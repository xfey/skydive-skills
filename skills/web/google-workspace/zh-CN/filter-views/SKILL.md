---
name: gws-filter-views
title: "筛选视图与共享过滤器"
description: "独立排序、保存命名视图，并用网址分享特定的筛选结果。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 表格", "筛选视图", "过滤视图", "筛选器", "仅限视图的筛选视图"]
sources:
  - title: "对数据进行排序和过滤"
    url: "https://support.google.com/docs/answer/3540681?hl=zh-Hans"
  - title: "使用截剪器过滤图表和表格"
    url: "https://support.google.com/docs/answer/9245556?hl=zh-Hans"
---

# 筛选视图与共享过滤器

**Google 表格 → 选择完整区域 → 数据 → 创建过滤视图**

- 包含标题及所有相关列。点列标题的过滤图标排序，或选“按条件过滤”“按值过滤”。

- 过滤视图（筛选视图）只改变自己的显示效果，修改可见单元格仍会影响共享数据。仅有查看权限时可创建临时过滤视图，关闭后无法保存。

- 编辑者可点“保存视图”，命名后保存。点右上角“关闭”退出，再从“数据 → 更改视图”重新打开。

![模式 / 影响谁 / 保存 / 需编辑权 · 过滤器 / 所有人 / 是 / 应用时 · 过滤视图 / 自己 / 可选 / 保存时 · 截剪器 / 自己 / 设为默认 / 添加时](./assets/diagram.svg)

- 一次只能启用一个视图。有文件权限的人都能打开已保存的视图。启用目标视图后复制浏览器网址即可分享。

- “数据 → 创建过滤器”（共享筛选器）会让所有人看到同一筛选结果。编辑者可调整条件或点“数据 → 移除过滤器”。

- 图表需要交互筛选时用“数据 → 添加截剪器”。除非设为默认值，选择只影响当前用户。
