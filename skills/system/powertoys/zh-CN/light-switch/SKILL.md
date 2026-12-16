---
name: powertoys-light-switch
title: "用 Light Switch 定时切换系统和应用主题"
description: "分别指定主题目标，让切换跟随日照或 Windows 夜灯计划。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["灯光开关", "计划模式", "夜灯"]
sources:
  - title: "灯光开关 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/light-switch"
  - title: "Power Display 显示器控制 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/power-display"
  - title: "LightSwitchProperties.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/settings-ui/Settings.UI.Library/LightSwitchProperties.cs"
---

# 用 Light Switch 定时切换系统和应用主题

分别指定主题目标，让切换跟随日照或 Windows 夜灯计划。

1. 启用 **PowerToys 设置 > Light Switch（灯开关）**。在深色模式应用范围中选择**系统**控制开始菜单与任务栏，选择**应用**控制支持的应用，也可全选。

2. 在**计划模式 > 固定时间**分别输入深色与浅色模式的开始时刻，使用每天的本地时间。

3. 选择**日落到日出**，同步 Windows 位置或提供坐标，并设置日出、日落各自提前或推迟的分钟数。

![固定时间 — 两个开始时刻 → 日照 — 日落到日出 → Windows — 跟随夜灯](./assets/diagram.svg)

4. **跟随夜灯**使用 Windows 夜灯计划。选择**关闭**仍可用 **Win+Ctrl+Shift+D** 手动切换。

5. 启用 Power Display 后，在应用显示器设置的选项中指定深色与浅色模式配置文件，即可随主题调整显示器参数。
