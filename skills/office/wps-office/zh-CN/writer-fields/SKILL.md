---
name: wps-office-writer-fields
title: "文档部件、域显示与更新"
description: "区分固定日期、自动更新的域与可复用图文集。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 文字", "域代码", "域结果", "自动图文集"]
sources:
  - title: "WPS文字文档部件功能使用指南"
    url: "https://help.wps.cn/c/docs-bjyxz/2104742028780359682"
  - title: "WPS文字交叉引用功能使用指南"
    url: "https://help.wps.cn/c/docs-yyyml/2104741986040401922"
---

# 文档部件、域显示与更新

文字中选 `插入 > 文档部件 > 日期`，指定语言和格式。日期需要随时间变化时勾选 **自动更新**。

1. 需要页码等动态结果时用 `插入 > 文档部件 > 域`。手打花括号只会得到普通文字。

2. 右键结果选 **更新域**。查看指令用切换域代码（Windows `Alt+F9` 切换全部）。切换显示本身不会刷新结果。

![域代码 · 域结果 · 自动图文集](./assets/writer-fields.svg)

3. Windows 的 `文件 > 选项 > 视图` 中，**域代码** 控制指令显示，**域底纹** 用于在屏幕上辨认域。

4. 要复用带格式的内容，选中后用 `文档部件 > 自动图文集 > 将所选内容保存到自动图文集库`，下次插入的是副本。
