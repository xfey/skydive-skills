---
name: powertoys-paste-structured
title: "将剪贴板内容转换为 Markdown 或 JSON"
description: "用本地操作保留链接标记，或将结构化数据转换为 JSON。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["高级粘贴", "Markdown", "JSON"]
sources:
  - title: "高级粘贴 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/advanced-paste"
---

# 将剪贴板内容转换为 Markdown 或 JSON

用本地操作保留链接标记，或将结构化数据转换为 JSON。

1. 复制带格式的选区，在文本插入点按 **Win+Shift+V** 打开**高级粘贴**。

2. 对于含 HTML 格式的数据，选**粘贴为 Markdown**。浏览器链接变为 `[名称](网址)`，粗体转成双星号标记。

3. 若剪贴板仅含纯文本，原链接地址或强调样式可能已丢失。应从带格式的显示页面复制。

![富文本链接 — HTML 锚点 → Markdown — 链接语法 → 结构化数据 — XML → JSON](./assets/diagram.svg)

4. 对于 XML 等结构化输入，选**粘贴为 JSON**，元素名称会成为键。两种转换均在本地运行，无需模型提供程序。

5. 在 **PowerToys 设置 > 高级粘贴 > 操作** 中分别分配直接粘贴快捷键。Markdown 和 JSON 默认都未绑定。
