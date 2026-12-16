---
name: wps-office-writer-restrict-editing
title: "限制编辑与例外用户"
description: "限制格式与编辑类型，区分本地窗体域和协作内容控件。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 文字", "限制编辑", "只读", "批注", "修订"]
sources:
  - title: "WPS文字限制编辑功能使用指南"
    url: "https://help.wps.cn/c/docs-syypz/2104741985713246209"
  - title: "WPS文字协作模式限制编辑功能使用指南"
    url: "https://help.wps.cn/c/docs-bjyxz/2104742018206519298"
  - title: "Guide to Using the Restrict Editing Feature in WPS Docs for Mac"
    url: "https://help.wps.com/c/wps-docs-review-commenting/2103063676784857090-guide-to-using-the-restrict-editing-feature-in-wps-docs-for-mac"
  - title: "Guide to Using Restrict Editing in WPS Docs Collaboration Mode on Mac"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2103063642097963010-guide-to-using-restrict-editing-in-wps-docs-collaboration-mode-on-mac"
---

# 限制编辑与例外用户

Mac 与 Windows 文字中点 `审阅 > 限制编辑`。本地文档勾选 **限制对选定的样式设置格式**，在 **设置** 中选择允许使用的样式。

1. 要限制内容，勾选 **设置文档的保护方式**。**不允许任何更改（只读）** 阻止修改，**批注** 允许讨论，**修订** 则让改动留下记录。

2. 本地的 **填写窗体** 开放窗体域。若协作文档使用内容控件，选择 **仅允许内容控件可编辑**。

![只读 · 批注 · 修订](./assets/writer-restrict-editing.svg)

3. 启动保护前，可在提供 **更多用户** 的窗格中指定例外编辑账号。点 **启动保护**，设置并确认密码。

4. 修改规则先在同一窗格点 **停止保护** 并输入密码。这里的密码用于解除编辑限制，限制打开文件还需单独设置打开密码。
