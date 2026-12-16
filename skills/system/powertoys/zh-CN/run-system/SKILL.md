---
name: powertoys-run-system
title: "用 Run 定位窗口、系统设置和 Shell 命令"
description: "用直接激活前缀查找运行中的进程、注册表项、服务和终端配置文件。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["PowerToys Run", "Window Walker", "注册表", "Shell"]
sources:
  - title: "PowerToys Run · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/run"
---

# 用 Run 定位窗口、系统设置和 Shell 命令

用直接激活前缀查找运行中的进程、注册表项、服务和终端配置文件。

1. 按 **Alt+Space** 输入 `<` 加标题或进程名。在 **Window Walker** 结果中按 **Enter** 切换到该窗口。

2. 用 `: hkcu` 查找当前用户下的**注册表**项。用 `$ display` 搜索 Windows 设置，或用 `$ device:` 按区域筛选。

3. 用 `!status:running` 列出正在运行的服务。按 **Tab** 进入服务操作。服务与应用窗口分属不同插件。

![窗口 — < + 标题 → 注册表 — : hkcu → Shell — > Shell:startup](./assets/diagram.svg)

4. 输入 `> Shell:startup` 通过 **Shell** 打开启动文件夹。用 `_ powershell` 选择指定的 Windows 终端配置文件。

5. 网页地址使用 `//` 加 URI，搜索词使用 `??`。若前缀不同，到 **PowerToys 设置 > PowerToys Run > 插件** 展开对应项目查看。
