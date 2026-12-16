---
name: libreoffice-writer-page-numbers
title: "页眉页脚与页码重排"
description: "控制页眉内容的共享范围，在指定样式的分页符处重排页码。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "页眉", "页脚", "页码"]
sources:
  - title: "定义不同的页眉与页脚"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/header_pagestyles.html"
  - title: "页码"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/pagenumbers.html"
  - title: "创建和应用页面样式"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/pagestyles.html"
---

# 页眉页脚与页码重排

选择`插入 > 页眉与页脚 > 页脚`，指定页面样式。页眉的操作相同。

1. 使用同一样式的页面共享内容。在`格式 > 页面样式`中调整首页或左右页是否共用内容。

2. 单击页脚，选择`插入 > 字段 > 页码`。总页数要另插页数字段。

![前置页样式 · 分页符 · 正文页样式](./assets/writer-page-numbers.svg)

3. 要从 1 重新编号，在`插入 > 更多分隔符 > 手动分隔符`中选择新页的页面样式，再启用更改页码。

4. 在页面样式中选择罗马或阿拉伯数字。字段偏移量引用其他页面，越界时结果可能为空。
