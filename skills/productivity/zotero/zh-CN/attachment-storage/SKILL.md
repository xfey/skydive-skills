---
name: zotero-attachment-storage
title: "文件副本、文件链接与相对路径"
description: "选择由谁管理附件，在各台电脑映射链接目录，并把链接转为存储副本。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["附加文件链接", "已链接附件的根目录", "storage"]
sources:
  - title: "Zotero · Adding Files to your Zotero Library"
    url: "https://www.zotero.org/support/attaching_files"
  - title: "Zotero · Advanced"
    url: "https://www.zotero.org/support/preferences/advanced"
  - title: "Zotero 8 · zh-CN · standalone.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/standalone.dtd"
---

# 文件副本、文件链接与相对路径

选中上级条目，打开回形针**添加附件**菜单。**附加文件...**会复制到 Zotero 存储目录，**附加文件链接…**沿用原路径。

1. 把文件拖到条目上会复制文件。拖放时按住 `⌘⌥`（`Ctrl+Shift`）直至松开鼠标则建立链接。拖到列表空白处会生成独立附件。

2. 在每台电脑的**设置 > 高级 > 文件和文件夹 > 已链接附件的根目录**点**选择…**，指向同一份外部同步文件树在本机的根目录。

![直接拖入 → storage/…/a.pdf · 按键拖入 → 外部文件 · 根目录 + papers/a.pdf → 本机路径](./assets/attachment-storage.svg)

3. 此目录下的链接用相对路径保存。Zotero 只同步链接信息，在外部移动文件可能导致失联。群组文库需要存储副本。

4. 选中链接附件，执行**工具 > 管理附件 > 转换已链接文件为已存储文件…**。若需保留外部副本，不要勾选删除原始文件。
