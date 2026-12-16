---
name: zotero-csl-preview-editor
title: "比较样式预览与编辑 CSL 副本"
description: "用所选条目比较样式输出，为自定义 CSL 文件设置独立标识。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["样式预览", "样式编辑器", "CSL", "定位符"]
sources:
  - title: "Zotero · Zotero Style Preview"
    url: "https://www.zotero.org/support/dev/citation_styles/preview_pane"
  - title: "Zotero · Editing CSL Styles - Step-by-Step Guide"
    url: "https://www.zotero.org/support/dev/citation_styles/style_editing_step-by-step"
  - title: "Zotero 8 · zh-CN · preferences.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/preferences.dtd"
---

# 比较样式预览与编辑 CSL 副本

在文库选择有代表性的记录，打开**设置 > 引用 > 样式预览**。同时选不同条目类型及同作者记录，便于比较格式差异。

1. 针对同一组选项比较引注和参考文献表。按体例筛选或调整语言，可单独观察日期、标签和标点变化。

2. 用**设置 > 引用 > 样式编辑器**查看一份 CSL 源码。选择样式并测试页码定位符。从属样式若只有链接，需编辑其独立的上级样式。

![选中的条目 → 样式预览 · 单份 CSL → 样式编辑器 · 新标题和 ID → 独立样式](./assets/csl-preview-editor.svg)

3. 修改副本 `<info>` 下的 `<title>` 和 `<id>`，避免被上游更新覆盖。若有自身链接也同步修改，再编辑对应宏、引注或参考文献表区块。

4. 另存为 `.csl` 文件，在**样式管理器**中安装。在文档中选取新标题并刷新以应用修改。
