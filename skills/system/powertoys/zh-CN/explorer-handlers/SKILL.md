---
name: powertoys-explorer-handlers
title: "选择文件资源管理器预览和缩略图处理程序"
description: "按显示位置启用文件类型，并排查预览空白问题。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["文件资源管理器加载项", "预览窗格", "缩略图"]
sources:
  - title: "文件资源管理器加载项 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/file-explorer"
---

# 选择文件资源管理器预览和缩略图处理程序

按显示位置启用文件类型，并排查预览空白问题。

1. 进入 **PowerToys 设置 > 文件资源管理器加载项 > 预览窗格**。分别启用 SVG、Markdown、PDF、源代码、QOI 或 G-code。启用后会替换该类型原有的预览处理程序。

2. 在资源管理器按 **Alt+P** 切换窗格并选择文件。若为空白，检查**文件夹选项 > 查看 > 在预览窗格中显示预览处理程序**。

3. 展开 SVG 调整棋盘格底色。Markdown 的**显示本地图像**可加载文档目录树内的图片，网络图片仍被阻止。

![仅预览窗格 — Markdown · 代码 → 两者均支持 — SVG · PDF · QOI → 仅缩略图 — STL](./assets/diagram.svg)

4. 在**缩略图预览**中分别启用 SVG、PDF、STL、G-code、二进制 G-code 或 QOI。切换到大图标查看缩略图。

5. STL 有独立背景色。新启用的缩略图处理程序可能需要重启才能生效，云存储管理的位置可能不显示缩略图。
