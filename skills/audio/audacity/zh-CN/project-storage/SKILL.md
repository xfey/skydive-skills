---
name: audacity-project-storage
title: "AUP3 备份、撤销历史与空间回收"
description: "区分另存与备份，通过压缩项目释放撤销数据占用的空间。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["AUP3", "备份项目", "历史", "正在压缩项目"]
sources:
  - title: "Audacity Manual · Managing Audacity Projects"
    url: "https://manual.audacityteam.org/man/audacity_projects.html"
  - title: "Audacity Manual · File Menu: Save Project"
    url: "https://manual.audacityteam.org/man/file_menu_save_project.html"
  - title: "Audacity Manual · History - Undo and Redo"
    url: "https://manual.audacityteam.org/man/undo_redo_and_history.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# AUP3 备份、撤销历史与空间回收

.aup3 项目保存可编辑轨道、片段和标签。音频导出生成不含这些项目结构的播放副本。

1. 用 `文件 > 保存项目 > 保存项目` **⌘S**（**Ctrl+S**）保存工作文件。编辑后会保留旧音频块以支持撤销。

2. `项目另存为` 会切换到新文件继续编辑。`文件 > 保存项目 > 备份项目` 另存一份快照并继续使用原项目。

3. 备份需用未占用的名称。重新打开时恢复保存的编辑状态，不会恢复上次会话的撤销序列。

![打开的项目 当前块与撤销块，备份项目 独立 .aup3，关闭后的项目 释放无用块](./assets/diagram.svg)

4. 在 `视图 > 历史` 查看各次编辑的空间占用。选中一行即可回到对应状态。从该状态重新编辑会丢弃后续重做步骤。

5. 保存并关闭项目触发自动压缩。等压缩完成再复制关闭后的 .aup3。片段仍引用的隐藏音频会保留。
