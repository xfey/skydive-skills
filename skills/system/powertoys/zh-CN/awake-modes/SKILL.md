---
name: powertoys-awake-modes
title: "设置 Awake 唤醒时长和屏幕行为"
description: "在倒计时、指定截止时间与无限期唤醒间选择，保留原电源计划。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["Awake", "保持屏幕开启", "到期时间"]
sources:
  - title: "Awake · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/awake"
---

# 设置 Awake 唤醒时长和屏幕行为

在倒计时、指定截止时间与无限期唤醒间选择，保留原电源计划。

1. 打开 **PowerToys 设置 > Awake** 并启用，展开**模式**。选择**继续使用所选电源计划**时由 Windows 决定睡眠行为。

2. 选择**无限期保持唤醒状态**，直到禁用或关闭前都阻止空闲睡眠。手动睡眠或休眠仍有效。

3. 选择**在某个时段保持唤醒状态**，设置小时与分钟。修改任一数值都会从最后一次更改重新计时。

![无限期 — 直到禁用 → 时间间隔 — 小时与分钟 → 到期 — 日期与时刻](./assets/diagram.svg)

4. 需要固定截止时间时选保持唤醒直到过期，指定本地日期与时刻。到期后恢复通常的电源计划。

5. 在自定义模式中另行开启**保持屏幕开启**。锁定 Windows 后电脑仍保持唤醒，但屏幕可关闭。解锁后重新保持亮屏。
