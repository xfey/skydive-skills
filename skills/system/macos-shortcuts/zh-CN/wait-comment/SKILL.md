---
name: macos-shortcuts-wait-comment
title: "等待、等待返回与不中断的反馈"
description: "按固定时间、切回快捷指令或确认对话框控制暂停方式。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["等待", "等待返回", "注释", "显示提醒", "显示通知"]
sources:
  - title: "使用“显示提醒”操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdb9661c761/7.0/mac/26"
  - title: "使用“显示通知”操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd2175adcab/7.0/mac/26"
  - title: "浏览操作列表 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdc33e4f4da/7.0/mac/26"
---

# 等待、等待返回与不中断的反馈

按固定时间、切回快捷指令或确认对话框控制暂停方式。

1. 搜索**等待**并设定秒数。按住 Control 键点按时长可指定数字变量。经过指定时间并不能确认其他 App 的操作已完成。

2. 在**打开 App** 后插入**等待返回**，暂停至用户返回“快捷指令”。切回后会执行下一操作。

3. 若要等用户点按**完成**，请用**显示提醒**。启用取消按钮即可允许中途退出运行。

![等待 — 2 秒 · 等待返回 — 切回快捷指令 · 显示通知 — 立即继续](./assets/diagram.svg)

4. 若下一操作应立即开始，请用**显示通知**。可在信息中插入变量以显示当前值。

5. 将**注释**拖到暂停操作之前，写明返回方式或时间单位。注释保留在编辑器中，运行时不会弹出提示。
