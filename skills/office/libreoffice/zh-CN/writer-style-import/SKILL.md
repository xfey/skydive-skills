---
name: libreoffice-writer-style-import
title: "导入样式与同名冲突"
description: "从模板或其他文档复制指定类别的样式。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "加载样式", "模板", "覆盖"]
sources:
  - title: "使用其他文档或模板中的样式"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/load_styles.html"
  - title: "从选项中更新样式"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/stylist_update.html"
---

# 导入样式与同名冲突

在目标 Writer 文档选择`样式 > 从模板加载样式`。

1. 选择模板类别及模板，或单击**从文件**指定现有文档作为来源。

2. 指定需要传入的样式类别。导入页面设置时要包含页面样式，传入编号定义时包含列表样式。

![模板 · 样式类别 · 覆盖](./assets/writer-style-import.svg)

3. 启用**覆盖**会替换同名定义，使用这些样式的现有内容也会改变。不勾选可保留本地定义。

4. 按 `⌘T`（`F11`）打开样式并应用新导入的条目。加载样式定义不会复制源文字。
