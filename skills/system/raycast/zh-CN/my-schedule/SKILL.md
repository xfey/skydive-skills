---
name: raycast-my-schedule
title: "从日程和菜单栏加入会议"
description: "选择日历来源、提前显示会议，分清打开日程与加入通话的操作。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["My Schedule", "Calendar", "Conference Link", "Menu Bar", "常用工具"]
sources:
  - title: "Calendar · Raycast Manual"
    url: "https://manual.raycast.com/calendar"
---

# 从日程和菜单栏加入会议

选择日历来源、提前显示会议，分清打开日程与加入通话的操作。

1. 先在 macOS「日历」同步账户，再到「系统设置 → 隐私与安全性 → 日历」允许 Raycast 访问。

2. 在 **Settings → Calendar → Enabled Calendars** 勾选要显示的日历。**Default Application** 决定在哪个 App 打开日程详情。

3. 运行 **My Schedule**。选中日程后按 `↩` 打开详情，按 `⌘↩` 通过会议链接入会。用 `⌘K` 处理邀请或复制空闲时间。

![Event + ↩ → 打开日程详情 · Event + ⌘↩ → 加入会议 · Menu bar → 提前 5 分钟显示会议](./assets/diagram.svg)

4. 将 **Show Events in Menu Bar** 从 **Never** 改为提前 5 分钟等选项。启用 **Only show events with a conference link** 仅显示带入会链接的日程。

5. 点菜单栏中的日程，选择入会操作。若下一场会议已显示在 **Root Search** 顶部，选中后按 `↩` 可直接入会。

6. **Display Options** 控制日程出现在主搜索的时间范围。自动入会由 **Auto Join Meetings** 单独控制，可启用 **Confirm before joining** 在入会前确认。
