---
name: wps-office-pdf-batch-rename
title: "批量重命名规则与编号"
description: "按顺序叠加字符处理规则，控制编号起点、位数与递增量。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS PDF", "批量重命名", "初始值", "位数", "递增量"]
sources:
  - title: "WPS PDF批量重命名功能使用指南"
    url: "https://help.wps.cn/c/pdf-bjyxz/2080534328248651778"
  - title: "Guide to Using Batch Rename Feature in WPS PDF"
    url: "https://help.wps.com/c/wps-pdf-editing-collaboration/2080534328248651778-guide-to-using-batch-rename-feature-in-wps-pdf"
---

# 批量重命名规则与编号

Windows PDF 功能区选 `工具 > 批量重命名`，支持 PDF 与图片。Mac 若无此入口，可在访达另行重命名。

1. **替换** 中填入查找字符与替换为，用 **添加规则** 继续追加。后一条规则处理前一条的结果。

2. 在 **插入** 设置开头或结尾追加内容。**删除** 可移除指定字符或全部数字等字符类别。

![初始值 · 位数 · 递增量](./assets/pdf-batch-rename.svg)

3. 在 **自定义** 中设置统一名称。初始值 5、位数 3、递增量 2 生成 005、007、009。位置可选首位或末位。

4. 点 **重命名** 前留意结果是否重名。**另存为副本** 保留原件，**覆盖原文件** 直接处理原文件组。
