---
name: powertoys-workspaces-launch
title: "设置工作区启动参数与窗口复用"
description: "为不同应用传入启动选项，修改布局时保留已有参数。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["工作区", "命令行参数", "移动现有窗口"]
sources:
  - title: "工作区 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/workspaces"
---

# 设置工作区启动参数与窗口复用

为不同应用传入启动选项，修改布局时保留已有参数。

1. 按 `` Win+Ctrl+` `` 编辑已有工作区，展开应用行，查看命令行参数和窗口位置尺寸。

2. 仅输入该应用支持的参数。例如 VS Code 的 `--reuse-window` 请求复用现有窗口。含空格的路径需加引号。

3. 启用**移动现有窗口**会定位已运行的实例，并启动其余应用。关闭时，是否新建实例由各应用决定。

![应用参数 — --reuse-window → 工作区 — 移动现有窗口 → 重新捕获 — 重置选项](./assets/diagram.svg)

4. 单实例应用仍可能移动唯一的窗口。直接编辑坐标可保留已存参数及各应用的管理员设置。

5. **启动并编辑**会打开布局供重新捕获。重新捕获会清除以前的参数和选项，撤销此次捕获可找回原配置。
