---
name: zotero-config-editor
title: "设置编辑器的值类型与阅读器选项还原"
description: "按完整键名查找隐藏设置，修改工具连续使用行为并单独恢复默认值。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["设置编辑器", "autoDisableTool", "隐藏设置"]
sources:
  - title: "Zotero · Zotero Settings"
    url: "https://www.zotero.org/support/preferences"
  - title: "Zotero · Hidden Preferences"
    url: "https://www.zotero.org/support/preferences/hidden_preferences"
  - title: "Zotero · Advanced"
    url: "https://www.zotero.org/support/preferences/advanced"
  - title: "Zotero 8 · Default preferences"
    url: "https://github.com/zotero/zotero/blob/8.0/defaults/preferences/zotero.js"
---

# 设置编辑器的值类型与阅读器选项还原

按 `⌘,`（`Ctrl+,`）或打开 **Zotero > 设置…**（Windows/Linux 为**编辑 > 设置…**），进入**高级 > 设置编辑器**。若出现高级设置警示，阅读后继续。

1. 搜索 `extensions.zotero.reader.autoDisableTool.`，定位已有的 `note`、`text` 和 `image` 三项。修改前记下原值。

2. 把 `extensions.zotero.reader.autoDisableTool.image` 从 `true` 切换为 `false`，框选后**选择区域**仍保持激活。另两项分别控制便签和文本框。

![.note → 便签 · .text → 文本框 · .image → 区域选择](./assets/config-editor.svg)

3. 布尔值可直接切换。数值和字符串用编辑控件修改并确认。例如 `extensions.zotero.annotations.noteTemplates.highlight` 接受 HTML 字符串。

4. 重新打开阅读器使初始化设置生效。点击已修改行的重置箭头恢复默认值，若原先已自定义则重新输入记录的值。
