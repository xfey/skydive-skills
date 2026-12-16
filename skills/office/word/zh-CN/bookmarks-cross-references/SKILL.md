---
name: word-bookmarks-cross-references
title: "书签与动态交叉引用"
description: "引用命名范围、标题或题注，修复范围扩张或目标已丢失的引用。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["书签", "交叉引用", "REF", "PAGEREF"]
sources:
  - title: "创建交叉引用 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/create-a-cross-reference"
  - title: "在 Word 文档或经典 Outlook 邮件中添加或删除书签 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/add-or-delete-bookmarks-in-a-word-document-or-outlook-message"
  - title: "Word 中的键盘快捷方式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/word/keyboard-shortcuts-in-word"
---

# 书签与动态交叉引用

**书签**为位置或范围命名，**交叉引用**从目标提取文字、编号或页码。

1. 选中要复用的文字，按 `⌘⇧F5`（`Ctrl+Shift+F5`）或选`插入 > 书签`。名称以字母开头，用下划线代替空格，点**添加**。

2. 打开`插入 > 交叉引用`，也可在 Mac 帮助菜单中搜索**交叉引用**（Windows `Alt+Q`）。设置**引用类型**为书签、标题或某种题注标签，再从列表中选目标。

![同一书签可返回文字或页码](./assets/bookmarks-cross-references.svg)

3. 在**引用内容**中按需选文字、页码或**只有标签和编号**。勾选**插入为超链接**还可跳转。按 `Shift+F9` 查看 REF 或 PAGEREF。

4. 要在目标前加条目，从上一段末尾回车，避免扩大隐藏书签。若提示找不到引用源，重建同名书签或重新插入交叉引用，再按 `F9`。
