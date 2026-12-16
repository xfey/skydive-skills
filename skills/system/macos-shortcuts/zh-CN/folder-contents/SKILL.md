---
name: macos-shortcuts-folder-contents
title: "文件引用与递归获取文件夹内容"
description: "引用固定文件，或运行时列出传入文件夹的内容。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["文件", "获取文件夹内容", "递归"]
sources:
  - title: "获取操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd5c2bd430f/7.0/mac/26"
  - title: "输入类型 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd7644168e1/7.0/mac/26"
  - title: "“查找”和“过滤”操作介绍 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd3c845e881/7.0/mac/26"
---

# 文件引用与递归获取文件夹内容

引用固定文件，或运行时列出传入文件夹的内容。

1. 在操作库搜索**文件**，添加后点按文件参数以选择固定项目。运行时才选取可用**选择文件**。

2. 处理目录时添加**文件夹**，或在接收操作中启用**文件夹**。“访达”选区传入的是文件夹对象本身。

3. 添加**获取文件夹内容**并点按文件夹参数，选取该记号。关闭**递归**时只列出第一层。

![文件夹 — 根目录 → 获取文件夹内容 — 启用递归 → 文件 — 根目录和子目录](./assets/diagram.svg)

4. 展开卡片并打开**递归**，即可包括子文件夹中的项目。此时同名文件可能来自不同路径。

5. 将结果传给**过滤文件**或**重复每一项**。若要检查位置，点按文件记号并选取路径属性。
