---
name: powerpoint-custom-shows
title: "自定义放映与放映后返回"
description: "让多个放映顺序共用页面，从总览页链接到指定放映序列。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [自定义放映, 放映后返回, 超链接, 设置幻灯片放映]
sources:
  - title: "创建并演示自定义放映 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/create-and-present-a-custom-show"
  - title: "Add commands to your presentation with action buttons | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/add-commands-to-your-presentation-with-action-buttons"
---

# 自定义放映与放映后返回

Mac 选择`幻灯片放映 > 自定义放映`，打开自定义放映列表并点 **+**（Windows 用`幻灯片放映 > 自定义放映 > 自定义放映 > 新建`）。输入名称。

1. 选择源页面并单击**添加**。在**自定义放映中的幻灯片**中用箭头调整顺序。**删除**只移除引用，保留源页面。

2. 在**自定义放映**中选择名称即可播放。要设为放映范围，用`幻灯片放映 > 设置幻灯片放映 > 放映幻灯片 > 自定义放映`。

![源幻灯片 (1 → 2 → 3 → 4)，自定义放映 (3 → 2)，放映后返回 (1 → 3 → 2 → 1)](./assets/custom-shows.svg)

3. 要创建分支，选对象后打开`插入 > 动作 > 单击鼠标`。在**链接到**（Windows 为**超链接到**）下选**自定义放映**，选择放映名称并勾选**放映后返回**。

4. 放完分支末页后回到原入口。编辑共用源页面会同时更新包含该页的所有自定义放映。
