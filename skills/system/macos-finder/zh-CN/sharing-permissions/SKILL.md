---
name: macos-finder-sharing-permissions
title: "所有权与包含项目的权限"
description: "分配用户访问权限、转移所有权，并区分单个文件夹与递归更改。"
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["共享与权限", "应用到包含的项目", "所有者"]
sources:
  - title: "更改文件、文件夹或磁盘的权限 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchlp1203/26/mac/26"
  - title: "获取文件、文件夹和磁盘信息 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchlp1774/mac"
---

# 所有权与包含项目的权限

分配用户访问权限、转移所有权，并区分单个文件夹与递归更改。

1. 选取`文件 > 显示简介`（`⌘I`），展开底部的“共享与权限”。若需要，点按锁并认证。

2. 在“名称”中选择用户或群组，也可用 **+** 添加。在“权限”栏按需选择“读与写”“只读”或“无法访问”。

3. 文件夹的“只写（投件箱）”允许用户投递项目，但无法浏览内容。所有者可打开此文件夹。

![只读 → 查看 · 读与写 → 查看和更改 · 只写 → 投递到文件夹](./assets/diagram.svg)

4. 要转移所有权，选中目标用户并选取`操作（…）> 使[用户名]成为所有者`。仅授予“读与写”不会转移所有权。

5. 只改文件夹时，现有子项目可能保留自己的权限。`操作 > 应用到包含的项目` 会把设置应用到各级内容，可能覆盖单独指定的例外。

6. 关闭简介前，操作菜单的“复原更改”可撤销对当前项目的编辑。递归应用前应记录子项目的特殊权限，不能依赖此命令重建它们。
