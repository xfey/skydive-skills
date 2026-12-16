---
name: powerpoint-kiosk-actions
title: "动作按钮与展台自动放映"
description: "将单击操作指向指定页面，结合定时换片实现无人值守放映。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [动作设置, 超链接到, 展台浏览, 循环放映, 换片方式]
sources:
  - title: "创建自运行的演示文稿 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/training/create-a-self-running-presentation"
  - title: "Add commands to your presentation with action buttons | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/add-commands-to-your-presentation-with-action-buttons"
  - title: "设置切换的计时和速度 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/set-the-timing-and-speed-of-a-transition"
---

# 动作按钮与展台自动放映

从`插入 > 形状 > 动作按钮`拖出按钮。已有形状可用`插入 > 动作`。**单击鼠标**和**鼠标移过**分别设置。

1. **超链接到 > 幻灯片**指定固定目标。**最近观看的幻灯片**按访问路径返回，**上一张幻灯片**按页序后退。

2. 在`视图 > 幻灯片母版`的版式上放共用导航按钮。覆盖按钮的页面对象可能截获单击。

![单击鼠标 (1 → 3)，最近观看的幻灯片 (3 → 1)，自动换片 (00:05)](./assets/kiosk-actions.svg)

3. 在`幻灯片放映 > 设置幻灯片放映`选择**在展台浏览（全屏幕）**。放映循环至按 Esc，单击背景不再换页。每个人工分支都需提供返回入口。

4. 自动播放时，在需要换页的页面设置`切换 > 换片方式 > 设置自动换片时间`，并启用**如果存在排练时间，则使用它**。缺少计时和动作的页面可能使循环停住。
