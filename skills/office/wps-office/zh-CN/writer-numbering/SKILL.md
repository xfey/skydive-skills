---
name: wps-office-writer-numbering
title: "多级编号与按章重排"
description: "逐级设置编号格式、文字缩进和下级编号的重置条件。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 文字", "多级编号", "一级标题", "重新开始", "延续编号"]
sources:
  - title: "WPS文字项目符号和编号功能使用指南"
    url: "https://help.wps.cn/c/docs-bjyxz/2104742037475151873"
  - title: "如何自定义文档多级编号？-WPS学堂"
    url: "https://www.wps.cn/learning/question/detail/id/1460.html"
  - title: "如何设置多级编号根据章节排序？-WPS学堂"
    url: "https://www.wps.cn/learning/question/detail/id/330222.html"
  - title: "Guide to Using Bullets and Numbering in WPS Docs for Mac"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2103063667528028161-guide-to-using-bullets-and-numbering-in-wps-docs-for-mac"
  - title: "How to set up multilevel numbering in WPS Writer"
    url: "https://www.wps.com/academy/how-to-set-up-multilevel-numbering-in-wps-writer/1862100/"
---

# 多级编号与按章重排

文字中点 `开始 > 编号 > 自定义编号`，切换到 **多级编号**，选中一种样式再点 **自定义**。Mac 版也可在单级编号的自定义窗口修改样式。

1. 左侧选 **级别** 2。在 **编号格式** 中保留上级和本级的编号占位符，中间可输入分隔点。直接键入的 1 不会随章节变化。

2. 展开高级选项，将二级编号关联到标题 2，一级编号关联到标题 1。这样应用同一组标题样式即可得到相应层级的编号。

![一级标题 · 重新开始 · 延续编号](./assets/writer-numbering.svg)

3. 起始编号设为 1。勾选 **在其后重新开始编号** 并指定 **级别1**，第二章的第一节即为 2.1。取消勾选可让下级序号跨章延续。

4. 按两位数宽度分别调整 **编号位置** 和 **文字位置**。在列表项开头按 `Tab` 降级，按 `Shift+Tab` 升级。
