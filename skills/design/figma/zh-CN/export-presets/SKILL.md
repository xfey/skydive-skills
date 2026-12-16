---
name: figma-export-presets
title: "PNG、SVG 与 PDF 的批量导出配置"
description: "组合导出倍率、文件后缀、矢量选项与画框边界，复用多规格导出配置。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [导出预设, SVG, PNG, PDF, 批量导出]
sources:
  - title: "Export static designs from Figma"
    url: "https://help.figma.com/hc/en-us/articles/360040028114-Export-static-designs-from-Figma"
  - title: "Export formats and settings for static designs"
    url: "https://help.figma.com/hc/en-us/articles/13402894554519-Export-formats-and-settings-for-static-designs"
  - title: "用了两年figma，总结的这几个小技巧让我的效率提升一大截！ | 人人都是产品经理"
    url: "https://www.woshipm.com/pd/5572215.html"
---

# PNG、SVG 与 PDF 的批量导出配置

导出画框保留内边距，导出路径取路径自身边界。**Slice** 可另行指定导出矩形。

- 选中图层，每点一次 **Export → +** 添加一组配置。层名中的斜杠会创建子目录。取消 **Fill → Show in exports** 可排除画框底色。

- **PNG** 输出尺寸等于源尺寸乘以倍率。设置 **1x**、**2x**、**3x**，分别将 **Suffix** 留空、填 **@2x** 与 **@3x**。

- 再加 **SVG**。打开选项，开启 **Outline text** 将文字转轮廓，避免字体依赖。代码需要定位元素时勾选 **Include “id” attribute**。

![同一源画框输出多倍率 PNG 和独立 SVG、PDF](./assets/export-presets.svg)

- 固定尺寸资源另加 **PDF**。Figma 导出 PDF 只支持 **1x**。单选一个画框，用 **Preview** 查看留白。

- 按 **Cmd+Shift+E**（Windows **Ctrl+Shift+E**）打开 **File → Export**。也可按 **Cmd+K**（Windows **Ctrl+K**）在快捷操作中搜 **Export**。核对当前页配置过的资源，取消无关项目，点 **Export**。
