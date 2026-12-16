---
name: unreal-engine-redirectors-migrate
title: "修复重定向器与迁移依赖"
description: "移动资产后更新引用，并将选定的资产及其依赖转入另一项目。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资产", "Redirectors", "Fix Up Redirectors", "Migrate"]
sources:
  - title: "Epic Games · 虚幻引擎中的资产重定向器"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/asset-redirectors-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 在虚幻引擎中迁移资产"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/migrating-assets-in-unreal-engine?application_version=5.6"
---

# 修复重定向器与迁移依赖

**内容浏览器 → 筛选器 → 其他筛选器 → 显示重定向器**

移动资产后更新引用，并将选定的资产及其依赖转入另一项目。

- 在内容浏览器内移动或重命名。旧路径的重定向器为未打开的包解析引用，可能占用原名称。

- 右键点击源文件夹 → **修复文件夹中的重定向器**，新版菜单可见**更新重定向器引用（Update Redirector References）**。也可对单项选择修复。

- 修复会重新保存引用包并移除已解决的重定向器。若仍有残留，签出只读的引用包再重试。

![旧路径 / 转向 · 修复 / 重新保存 · 迁移 / 携带依赖](./assets/controls.svg)

- 右键点击资产 → **资产操作 → 迁移**。检查**资产报告**，取消必要依赖可能破坏材质或蓝图链接。

- 选择目标项目的 **Content** 目录。迁移保留相对路径。逐个处理同路径覆盖提示，并在目标项目启用必要插件。
