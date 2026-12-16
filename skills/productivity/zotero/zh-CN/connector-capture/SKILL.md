---
name: zotero-connector-capture
title: "Connector 转换器、多选保存与快照"
description: "切换网站转换器，勾选检索结果，区分网页快照和出版商 PDF。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["Zotero Connector", "转换器", "网页", "快照"]
sources:
  - title: "Zotero 8 · Release overview"
    url: "https://www.zotero.org/blog/zotero-8/"
  - title: "Zotero · Adding Items to Zotero"
    url: "https://www.zotero.org/support/adding_items_to_zotero"
  - title: "Zotero · Adding Files to your Zotero Library"
    url: "https://www.zotero.org/support/attaching_files"
  - title: "Zotero 8 · zh-CN · connector.json"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/connector.json"
---

# Connector 转换器、多选保存与快照

在文章详情页将鼠标移到浏览器工具栏的**保存到 Zotero**。图标表示识别出的条目类型，提示文字可查看采用的转换器。

1. 单击保存条目和可获取的附件。保存浮层关闭前可展开，切换目标分类或填写标签。8 中浮层支持标签自动补全和添加笔记。

2. 文件夹图标表示有多条结果。点击后勾选所需条目并确认。先打开单条详情页往往能获取更全的元数据和 PDF 链接。

![文章详情页 → 元数据和 PDF · 结果列表文件夹 → 勾选多条 · 网页 → 离线快照](./assets/connector-capture.svg)

3. 右击保存按钮（Safari 中右击网页空白处）查看备选转换器。默认只抓到网页标题时，改选该网站专用的转换器。

4. 网页选项中，含快照的方式会保存离线页面，不含快照的方式保留网页记录和网址。直接保存 PDF 则会触发元数据检索。
