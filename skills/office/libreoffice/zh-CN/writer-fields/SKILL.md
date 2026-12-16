---
name: libreoffice-writer-fields
title: "固定字段与动态字段"
description: "插入日期与文档属性，切换字段名称与结果显示。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "字段", "日期", "文档信息"]
sources:
  - title: "关于字段"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/fields.html"
  - title: "插入固定或可变的日期字段"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/fields_date.html"
  - title: "字段"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/01/04090000.html"
---

# 固定字段与动态字段

按 `⌘F2`（`Ctrl+F2`）或通过`插入 > 字段 > 更多字段`选择 Writer 字段类型、格式和选项。

1. 在文档页选择日期。固定日期保留插入时的值，可变日期在更新时取当前日期。

2. 文档信息字段读取标题、作者等属性。在`文件 > 属性`中修改源数据。

![固定 · 可变 · 纯文本](./assets/writer-fields.svg)

3. 切换`视图 > 字段名称`查看标识。字段背景颜色便于定位结果，不会打印成底色。

4. 按 `F9` 刷新字段。字段转换成文本后保留显示值，后续不再更新。
