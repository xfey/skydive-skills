---
name: indesign-smart-text-reflow
title: "主要文本框架与智能文本重排"
description: "根据文章长度自动增减页面，保留对页关系并控制空白页删除条件。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["主要文本框架", "智能文本重排", "删除空白页面"]
sources:
  - title: "设置智能文本重排"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-and-manage-text/add-and-import-text/set-up-smart-text-reflow.html"
  - title: "创建和应用主页面"
    url: "https://helpx.adobe.com/cn/indesign/desktop/create-and-organize-pages/create-and-manage-parent-pages/create-parent-pages.html"
  - title: "串接文本框架"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-and-manage-text/add-and-import-text/thread-text-frames.html"
---

# 主要文本框架与智能文本重排

主要文本框架在切换主页版面时承接正文。智能文本重排可在编辑时延长这条文本串接。

1. **主页设置**　在 `窗口 > 页面` 打开主页。选中文本框架，用左上角附近的图标指定为主要文本框架。每页指定一个，对页需将左右主要框架串接。

2. **范围**　在 `InDesign > 首选项 > 文字`（Windows 为 `编辑 > 首选项 > 文字`）启用**智能文本重排**。取消**限制为主要文本框架**后，跨页手动串接的框架也可增页。

![主要文本框架 · 串接左右主页 · 保留跨页版面 · 重排时成对插页](./assets/smart-text-reflow.svg)

3. **插入**　将**添加页面到**设为文章结尾可在该篇之后插页，也可选节结尾或文档结尾。保留跨页版面可在对页文档中部成对插页。

4. **缩减**　仅当排空的文本框架是页面上唯一的对象时，**删除空白页面**才会移除该页。非主要串接即使原框架有多栏，新页也可能采用整页单栏框架。
