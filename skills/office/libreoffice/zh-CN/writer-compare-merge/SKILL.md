---
name: libreoffice-writer-compare-merge
title: "比较文档与合并文档"
description: "找回未追踪的差异，或汇集同源副本中的修订。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "比较文档", "合并文档", "追踪修订"]
sources:
  - title: "比较文档版本"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/guide/redlining_doccompare.html"
  - title: "合并版本"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/guide/redlining_docmerge.html"
  - title: "LibreOffice 25.2 · 比较文档版本"
    url: "https://help.libreoffice.org/25.2/zh-CN/text/shared/guide/redlining_doccompare.html"
  - title: "LibreOffice 25.2 · 合并版本"
    url: "https://help.libreoffice.org/25.2/zh-CN/text/shared/guide/redlining_docmerge.html"
---

# 比较文档与合并文档

独立编辑的版本使用**比较文档**，保留修订记录的同源副本使用**合并文档**。

1. 打开较新版本。26.x 选`文件 > 比较文档`，25.x 选`编辑 > 追踪修订 > 比较文档`，再指定较早的原稿。

2. 新增内容标为插入，缺失内容标为删除。交换文件顺序会颠倒差异的含义。

![比较 · 合并 · 管理](./assets/writer-compare-merge.svg)

3. 合并时先打开原稿。26.x 选`文件 > 合并文档`，25.x 选`编辑 > 追踪修订 > 合并文档`。指定审阅副本，除已记录的修订外，文字须与原稿一致。

4. 先汇集其余副本再接受修订。用`编辑 > 追踪修订 > 管理`处理汇总后的列表。
