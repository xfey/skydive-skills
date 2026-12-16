---
name: powertoys-file-locksmith
title: "用 File Locksmith 定位文件占用进程"
description: "找出目录中被占用的文件，并在应用释放文件后重新扫描。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["文件锁定工具", "文件占用", "进程"]
sources:
  - title: "文件锁定工具 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/file-locksmith"
---

# 用 File Locksmith 定位文件占用进程

找出目录中被占用的文件，并在应用释放文件后重新扫描。

1. 启用 **PowerToys 设置 > File Locksmith（文件锁定工具）**。在资源管理器选择一个或多个文件或目录，目录扫描包含所有下级内容。

2. 右键选择**显示更多选项 > 使用 File Locksmith 解锁**。工具打开后会列出当前占用所选项目的进程。

3. 展开各进程查看占用的文件。一个文件可被多个进程占用，一个进程也可能占用多个路径。

![选择范围 — 目录树 → 展开 — 进程 → 文件 → 刷新 — 重新加载](./assets/diagram.svg)

4. 初次扫描看不到其他用户的进程时，选择**以管理员身份重新启动**。

5. 在占用程序中关闭文档，选择**重新加载**。**结束任务**会终止整个进程，未保存的文档可能丢失。已退出的进程会自动消失。
