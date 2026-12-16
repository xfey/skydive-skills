---
name: libreoffice-writer-master-documents
title: "主控文档与子文档链接"
description: "在 ODM 中组织 ODT 文件，更新总目录与统一样式。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "主控文档", "子文档", "ODM"]
sources:
  - title: "主控文档和子文档"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/globaldoc.html"
  - title: "使用主控文档和子文档"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/globaldoc_howtos.html"
---

# 主控文档与子文档链接

选择`文件 > 新建 > 主控文档`，保存为 `.odm`。按 `F5` 打开导航器，管理链接和文字块。

1. 在导航器中用`插入 > 文件`将各 `.odt` 插入选中项之前。拖动条目改变顺序。

2. 双击子文档编辑源文件。移除导航器条目仅解除链接，磁盘文件仍然保留。

![子文档 · 主控文档 · 更新](./assets/writer-master-documents.svg)

3. 同名样式以主控文档定义为准。各文件使用相同模板可减少单独打开时的版式差异。

4. 在条目之间插入文字块或总目录。先更新链接再更新目录，页码才会反映合并后的版式。
