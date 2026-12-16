---
name: zotero-plugin-manager
title: "安装 XPI 插件与排查兼容性问题"
description: "区分原生功能和可选扩展，安装兼容版本并单独停用排查。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["插件", "XPI", "Better BibTeX"]
sources:
  - title: "Zotero · Plugins for Zotero"
    url: "https://www.zotero.org/support/plugins"
  - title: "Zotero · Word Processor Plugins"
    url: "https://www.zotero.org/support/word_processor_integration"
  - title: "Zotero 8 · zh-CN · zotero.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/zotero.ftl"
---

# 安装 XPI 插件与排查兼容性问题

在桌面 Zotero 选**工具 > 插件**。从可信发布页下载适配当前 Zotero 主版本的 `.xpi` 文件。源码 ZIP 无法直接作为安装包使用。

1. 把 XPI 拖入插件管理窗口。核对插件名称，确认安装，按提示重启 Zotero。扩展能够访问本地文件和文库数据。

2. 升级后功能异常，可先停用疑似插件，重新打开 Zotero 并重复原操作。逐个启用兼容扩展以定位冲突。

![.csl → 样式管理器 · .xpi → 工具 / 插件 · 浏览器扩展 → Connector](./assets/plugin-manager.svg)

3. BibTeX 和 BibLaTeX 导出是内置功能。Better BibTeX 另外提供导出器、引用关键词生成规则与自动导出功能，装好插件后才有相应设置。

4. `.csl` 文件用**设置 > 引用 > 样式管理器**安装。Connector 装在浏览器。Word 与 LibreOffice 插件随 Zotero 提供，可在**引用 > 文档编辑软件**中重新安装。
