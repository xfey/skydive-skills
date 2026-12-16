---
name: gimp-xcf-export
title: "XCF 母版与重复导出"
description: "保留可编辑的图层、路径和效果，单独更新交付文件。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["另存为", "XCF", "保存副本", "导出为", "覆盖"]
sources:
  - title: "GIMP 3.0 — 保存"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-file-save.html"
  - title: "GIMP 3.0 — Export As…"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-file-export-as.html"
  - title: "GIMP 3.0 — Export… and Overwrite…"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-file-export.html"
---

# XCF 母版与重复导出

保存关联 XCF 工程，导出关联独立的渲染或交换文件。

`文件 > 另存为`，快捷键 **Cmd+Shift+S**（Windows/Linux 为 **Ctrl+Shift+S**）

1. 工作文件用 **.xcf**。后续按 **Cmd+S**（Windows/Linux 为 **Ctrl+S**）保存，包括兼容的 3.0 图层效果。
2. 用`文件 > 保存副本`另存 XCF 而不改当前工程名。旧版 2.10 可能无法打开含 3.0 专属功能的文件。
3. 按 **Cmd+Shift+E**（Windows/Linux 为 **Ctrl+Shift+E**）打开`文件 > 导出为`，输入 .png 或 .tif 等扩展名。

![可编辑 XCF · 导出分支 · 输出文件](./assets/diagram.svg)

4. 确认文件名后设格式选项。手动选择文件类型可覆盖按扩展名自动判断的结果。
5. 按 **Cmd+E**（Windows/Linux 为 **Ctrl+E**）重复当前导出。导入的文件可能显示覆盖，先看文件菜单目标。XCF 需单独保存。
