---
name: gimp-undo-history
title: "撤消历史与保留不同版本"
description: "回到中间状态，保留仍需使用的后续修改。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["撤消历史", "重做", "再制", "XCF", "工作区"]
sources:
  - title: "GIMP 3.0 — Undo History Dialog"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-undo-dialog.html"
  - title: "GIMP 3.0 — 撤销"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-concepts-undo.html"
---

# 撤消历史与保留不同版本

每幅图像只有一条历史记录。撤消后做新编辑会清掉后面的重做记录。

`窗口 > 可停靠对话框 > 撤消历史`，快捷键 **Cmd+Z**（Windows/Linux 为 **Ctrl+Z**）

1. 快捷键撤消一步。在对话框中点缩略图可一次跳过多步。
2. 点后面的行可重做到该步。只切换历史位置仍可前后移动。
3. 到达要保留的状态后用`图像 > 再制`。副本以此时的图层结构开始独立记录。

![历史记录 · 回退一步 · 复制图像](./assets/diagram.svg)

4. 返回原图，选回较后的状态再继续。清空历史会释放内存，同时删除这些回退点。
5. 要长期保留节点，分别保存 XCF。关闭图像会丢弃撤消历史，即使已经保存。
