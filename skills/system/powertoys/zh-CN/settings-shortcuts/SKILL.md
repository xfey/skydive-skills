---
name: powertoys-settings-shortcuts
title: "查找 PowerToys 设置并解决快捷键冲突"
description: "快速定位设置项，区分启用工具与激活功能，处理重复按键绑定。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["常规设置", "快速访问", "快捷键冲突"]
sources:
  - title: "常规设置 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/general"
---

# 查找 PowerToys 设置并解决快捷键冲突

快速定位设置项，区分启用工具与激活功能，处理重复按键绑定。

1. 从通知区域打开 **PowerToys 设置**。在顶部搜索框输入控件或工具名称，选择匹配项，或按 **Enter** 查看所有结果。

2. 在**常规**中打开**启动时运行**，让快捷键在登录后可用。启用显示系统托盘图标可保留浮出面板入口。

3. 在**常规 > 快速访问浮出控件**启用快速访问并指定快捷键。浮出面板用于开关工具，各工具另有激活控件。

![设置搜索 — Enter → 冲突 — 相同组合键 → 处理 — 重新分配其一](./assets/diagram.svg)

4. 弹出 **PowerToys 快捷方式冲突**窗口时，查看共用同一组合的模块。在窗口中重新分配其中一个热键，或移除不用的绑定。

5. 忽略冲突只会隐藏相应警告，两个绑定均保持原状。若与其他 Windows 应用冲突，还要查看该应用自身的设置。
