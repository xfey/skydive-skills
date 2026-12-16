---
name: word-field-controls
title: "域代码、更新、锁定与解除链接"
description: "插入真正的域括号，切换代码和结果，区分暂停更新与转为静态文字。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["域代码", "更新域", "锁定域", "解除域链接"]
sources:
  - title: "在 Word 中插入、编辑和查看字段 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/insert-edit-and-view-fields-in-word"
  - title: "Word 中的键盘快捷方式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/word/keyboard-shortcuts-in-word"
  - title: "更新字段 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/update-fields"
---

# 域代码、更新、锁定与解除链接

**域**同时保存指令和显示结果。显示代码与重新计算是两个独立操作。

1. 选`插入 > 域`（Windows `插入 > 文档部件 > 域`）或按 `⌘F9`（`Ctrl+F9`）。在生成的括号中输入 `DATE \@ "yyyy-MM-dd"`。手打花括号只会显示原文。Windows 提供的专用域编辑对话框比 Mac 多。

2. `Shift+F9` 切换选中域，`⌥F9`（`Alt+F9`）切换所有域代码。按 `F9` 更新选区。Mac 功能键若控制硬件，需加按 Fn。

![域操作之后保留的内容](./assets/field-controls.svg)

3. 在正文按 `⌘A`（`Ctrl+A`）再按 `F9`。页眉、页脚及文本框需分别更新。分页变化后再更新依赖页码的引用。

4. 用 `⌘F11`（`Ctrl+F11`）锁定所选域，`⌘⇧F11`（`Ctrl+Shift+F11`）解除锁定。`⌘⇧F9`（`Ctrl+Shift+F9`）可将支持解除链接的域转为当前结果。
