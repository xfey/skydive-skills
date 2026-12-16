---
name: powertoys-workspaces-capture
title: "捕获并重新启动工作区布局"
description: "保存多应用窗口布局，分别查看每个窗口的启动和定位进度。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["工作区", "捕获", "桌面快捷方式"]
sources:
  - title: "工作区 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/workspaces"
---

# 捕获并重新启动工作区布局

保存多应用窗口布局，分别查看每个窗口的启动和定位进度。

1. 在 **PowerToys 设置 > 工作区** 启动编辑器，或按 `` Win+Ctrl+` ``。选择**创建工作区**。

2. 在仍可操作的桌面上打开、关闭和排列窗口。目标窗口就位后选**捕获**。

3. 命名工作区，移除多余条目，展开应用以修正坐标和宽高。

![排列 — 实时窗口 → 捕获 — 坐标与尺寸 → 启动 — 桌面快捷方式](./assets/diagram.svg)

4. 保存前勾选创建桌面快捷方式即可直接启动。也可重新打开编辑器，选工作区旁的**启动**。

5. 进度对话框区分正在启动、已定位和失败的应用。恢复坐标能重现贴靠窗口的外形，但不会恢复贴靠关系。
