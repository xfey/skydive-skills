---
name: macos-shortcuts-manual-variables
title: "循环内外的设定变量与添加到变量"
description: "区分覆盖单值、逐项累积和复用魔法变量。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["设定变量", "添加到变量", "魔法变量"]
sources:
  - title: "变量类型 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdd2b316022/7.0/mac/26"
  - title: "使用变量 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdd02c2780c/7.0/mac/26"
  - title: "使用“重复”操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdc11deb2c1/7.0/mac/26"
---

# 循环内外的设定变量与添加到变量

区分覆盖单值、逐项累积和复用魔法变量。

1. 在操作库中搜索**设定变量**。填写**变量名称**，需要时点按末尾参数以更换默认输入。

2. 再次设定同名变量会覆盖旧值。后续引用读取的是实际执行路径上赋予的值。

3. 选**添加到变量**并指定同一变量，按顺序追加。先后加入 A、B 会得到列表，若需字符串可再合并。

![设定变量 — A → 添加到变量 — A, B → 设定变量 — C](./assets/diagram.svg)

4. 在**重复每一项**前初始化，在循环内部追加。若每轮都重新设定变量，先前的项目会被覆盖。

5. 对无需改写的结果，选`插入变量 > 选择变量`并点按来源记号。两类变量都只属于本次运行。
