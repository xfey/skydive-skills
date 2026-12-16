---
name: powertoys-palette-search
title: "在命令面板中搜索并执行操作"
description: "把查询交给内置命令，直接用键盘选择结果和操作。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["命令面板", "命令", "快捷操作"]
sources:
  - title: "命令面板 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/command-palette/overview"
  - title: "命令面板设置 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/command-palette/settings"
---

# 在命令面板中搜索并执行操作

把查询交给内置命令，直接用键盘选择结果和操作。

1. 在 **PowerToys 设置 > 主页** 启用**命令面板**。按 **Win+Alt+Space** 输入应用名，按 **Enter** 运行选中项。

2. 输入 `file` 加空格和名称搜索文件，用 `??` 搜索网页，`$` 搜索 Windows 设置。在紧凑视图中按 **↓** 或 **Tab** 展开列表。

3. 用 `> Shell:startup` 打开启动文件夹，或用 `= sqrt(256)` 计算。搜索**切换窗口**可激活已打开的窗口。

![打开面板 — Win + Alt + Space → 搜索文件 — file + 名称 → 选中首行 — Alt + Shift + 1](./assets/diagram.svg)

4. 默认 **Alt+1** 到 **Alt+9** 执行可见行。**Alt+Shift+数字** 仅选中该行，**Ctrl+K** 打开操作菜单。

5. 用 **Ctrl+Enter** 执行次要命令，支持提升权限的结果可用 **Ctrl+Shift+Enter** 以管理员身份运行。在**设置 > 常规**中调整数字键行为。
