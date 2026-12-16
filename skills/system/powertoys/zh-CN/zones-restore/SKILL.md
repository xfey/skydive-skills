---
name: powertoys-zones-restore
title: "恢复 FancyZones 窗口位置并排除应用"
description: "区分窗口定位规则的优先级，并处理无法贴靠的应用。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["FancyZones", "排除的应用", "窗口行为"]
sources:
  - title: "FancyZones · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/fancyzones"
---

# 恢复 FancyZones 窗口位置并排除应用

区分窗口定位规则的优先级，并处理无法贴靠的应用。

1. 在 **PowerToys 设置 > FancyZones** 打开将新窗口移到上次已知区域的选项，贴靠一次应用来记录位置。

2. 可同时启用移至当前活动监视器。上次区域规则关闭或应用没有记录时，才会使用此项。

3. 分辨率改变时可让窗口保持分区。切换布局时可按原区域编号匹配新尺寸和位置。解除贴靠时可恢复窗口原始大小。

![已记录应用 — 上次分区 → 无记录 — 活动显示器 → 排除指定程序 — Notepad.exe](./assets/diagram.svg)

4. 在排除贴靠的应用列表中每行输入一个名称。`Notepad` 也匹配 Notepad++，用 `Notepad.exe` 可缩小范围。

5. 若某类窗口无法贴靠，分别查看弹出窗口和子窗口的贴靠开关。目标以管理员身份运行时，PowerToys 也要提升权限。
