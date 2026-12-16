---
name: sketchup-layout-scrapbooks
title: "LayOut 剪贴簿与共享自动文本"
description: "复用详图符号，通过共享图层让各页图签自动更新。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["LayOut", "剪贴簿", "自动文本", "共享图层"]
sources:
  - title: "LayOut · Working with Scrapbooks of Reusable Entities"
    url: "https://help.sketchup.com/zh-cn/layout/working-scrapbooks-reusable-entities"
  - title: "LayOut · Automating Title Block Text with Auto-Text Tags"
    url: "https://help.sketchup.com/zh-cn/layout/automate-titleblocks"
  - title: "LayOut · Using Layers"
    url: "https://help.sketchup.com/zh-cn/layout/using-layers"
---

# LayOut 剪贴簿与共享自动文本

在 LayOut 打开**窗口 → 剪贴簿**。选集合与页面，把实体拖到图纸。要连续放置，先单击源对象，再逐点单击各目标位置。

- 自制符号时，在 LayOut 文档中将相关线条与文字成组。选**文件 → 另存为剪贴簿**，命名并选文件夹。每张文档页对应剪贴簿一页。

- **剪贴簿 → 编辑**打开源文档。修改并保存后供后续插入使用。图纸上已放置的是可独立编辑的副本。

![剪贴簿  ·  放置副本 · 共享字段  ·  各页编号](./assets/controls.svg)

- 统一图签时，在**图层 → 添加新图层**后单击单页图标，切换成四页共享图标。在该图层放置一次图框即可。

- 在文本框选**文本 → 插入自动文本**，或键入 `<PageNumber>` 与 `<PageName>`。共享字段按当前显示页分别求值。

- **文本 → 自定义自动文本**打开文档设置，可修改公司、日期格式与自定义值。定位后锁定共享图层，避免普通选择时选中图框。
