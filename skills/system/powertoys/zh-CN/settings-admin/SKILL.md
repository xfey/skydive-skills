---
name: powertoys-settings-admin
title: "让 PowerToys 与管理员窗口权限匹配"
description: "排查只在管理员应用中失效的快捷键或窗口移动操作。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["常规设置", "管理员模式", "提升权限的应用"]
sources:
  - title: "常规设置 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/general"
  - title: "管理员模式 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/administrator"
---

# 让 PowerToys 与管理员窗口权限匹配

排查只在管理员应用中失效的快捷键或窗口移动操作。

1. 在 **PowerToys 设置 > 常规 > 管理员模式** 启用针对已提升权限应用的警告，以便发现权限不匹配。

2. 分别在普通窗口和已提升权限的目标上尝试 **Win+Ctrl+T** 置顶或按 **Shift** 拖动。仅普通窗口有效时，可能存在权限差异。

3. 在常规页选择**以管理员身份重新启动**并确认 Windows 提示。重启后的实例即可与管理员窗口交互。

![普通窗口 — 标准权限 → 管理员窗口 — 输入受限 → 重新启动 — 管理员权限](./assets/diagram.svg)

4. 键盘管理器映射和 FancyZones 定位都会受此限制。已禁用的模块仍需单独启用。

5. **始终以管理员身份运行**会影响整个套件之后的启动。只需本次提升权限时可保持关闭。
