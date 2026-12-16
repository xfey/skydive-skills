---
name: zotero-google-docs
title: "Google 文档授权与引注链接"
description: "通过 Connector 菜单插入引注，在协作中识别并重新链接断开的引用。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 文档", "Zotero Connector", "重新链接引注"]
sources:
  - title: "Zotero · Using Zotero with Google Docs"
    url: "https://www.zotero.org/support/google_docs"
  - title: "Zotero · Word Processor Plugins"
    url: "https://www.zotero.org/support/word_processor_integration"
  - title: "Zotero 8 · zh-CN · connector.json"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/connector.json"
---

# Google 文档授权与引注链接

在已启用 Zotero Connector 的浏览器中打开文档，保持桌面 Zotero 运行。在 Google 文档选 **Zotero > Add/Edit Citation**（添加/编辑引注）。

1. 首次授权时选择拥有该文档编辑权限的 Google 账号。它与 Zotero 同步账号相互独立。

2. 在 Zotero 对话框选来源，点气泡补充页码后确认。**Zotero > Preferences**（首选项）调整文档样式，**Add/Edit Bibliography**（添加/编辑参考文献表）插入参考文献表。

![Connector → Zotero 菜单 · 桌面 Zotero → 选择文献 · 刷新 → 更新参考文献表](./assets/google-docs.svg)

3. 移动或编辑引注的协作者也应使用 Connector。若提示引注已断开，点**重新链接引注**，选择正确记录后执行 **Refresh**（刷新）。

4. 需要静态下载稿时，用**文件 > 复制…**创建副本，在副本执行 **Zotero > Unlink Citations**（取消链接引注）。直接下载动态文档可能露出 zotero.org 链接。
