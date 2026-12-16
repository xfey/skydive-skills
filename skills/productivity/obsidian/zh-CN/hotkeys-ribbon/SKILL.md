---
name: obsidian-hotkeys-ribbon
title: "快捷键冲突与功能区显示"
description: "按键查找冲突，恢复默认绑定，调整桌面功能区按钮的顺序与可见性。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["快捷键", "按快捷键筛选", "功能区"]
sources:
  - title: "Obsidian 帮助 · 快捷键"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%94%A8%E6%88%B7%E7%95%8C%E9%9D%A2/%E5%BF%AB%E6%8D%B7%E9%94%AE.md"
  - title: "Obsidian 帮助 · 功能区"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%94%A8%E6%88%B7%E7%95%8C%E9%9D%A2/%E5%8A%9F%E8%83%BD%E5%8C%BA.md"
---

# 快捷键冲突与功能区显示

一个命令可以绑定多组按键。隐藏功能区图标后，原快捷键仍然有效。

1. 打开`设置 > 快捷键`，输入命令名，或用**按快捷键筛选**录入组合键。筛选菜单可查看**已分配**、**未分配**及冲突项。

2. 点 **+**，按下组合键，若出现**保存**就确认。再次点 + 可保留第二组绑定。键名按美式键盘显示。

![同一组合键对应两个命令](./assets/hotkeys-ribbon.svg)

3. 查看冲突的命令，在不需要的绑定旁点 ×，也可对该命令执行**恢复默认**。系统编辑快捷键不在此处管理。

4. 右键单击左侧边栏开关，选**功能区**显示工具栏。拖动图标排序，右键单击功能区空白处可取消勾选单个按钮。
