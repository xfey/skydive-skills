---
name: indesign-baseline-grid
title: "基线对齐与文档网格间距"
description: "让网格增量匹配行距，指定对齐行并计算对象贴齐间隔。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["基线网格", "文档网格", "行距", "网格对齐"]
sources:
  - title: "使用基线网格"
    url: "https://helpx.adobe.com/cn/indesign/desktop/layout-and-grid-tools/grids/use-a-baseline-grid.html"
  - title: "使用文档网格"
    url: "https://helpx.adobe.com/cn/indesign/desktop/layout-and-grid-tools/grids/use-a-document-grid.html"
  - title: "设置框架网格属性"
    url: "https://helpx.adobe.com/cn/indesign/desktop/layout-and-grid-tools/grids/set-frame-grid-properties.html"
---

# 基线对齐与文档网格间距

基线网格让各栏文字齐行。文档网格为对象提供水平和垂直贴齐点。

1. **原点**　进入 `InDesign > 首选项 > 网格`（Windows 为 `编辑 > 首选项 > 网格`）。将**相对于**设为上边距，开始设为 0，每隔增量取正文行距，如 12 pt。

2. **对齐行**　在 `段落样式选项 > 缩进和间距` 中设置网格对齐。所有行均对齐时，14 pt 行距在 12 pt 网格上可能要跨两格，即 24 pt。仅首行对齐时，后续行仍相隔 14 pt。

![所有行 · 12 pt 网格 · 14 pt 行距跳至 24 pt · 仅首行 · 后续行保持 14 pt 行距](./assets/baseline-grid.svg)

3. **局部网格**　在 `对象 > 文本框架选项 > 基线选项` 勾选**使用自定义基线网格**，单独指定间距。缩放低于视图阈值只会隐藏网格线，对齐仍有效。

4. **对象**　文档网格线间距设为 20 mm，细分设为 4，每格即 5 mm。从 `视图 > 网格和参考线` 显示网格，另行启用**贴齐文档网格**。
