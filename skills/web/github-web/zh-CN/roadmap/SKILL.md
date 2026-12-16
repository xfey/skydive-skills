---
name: github-web-roadmap
title: "路线图条形与日期标记"
description: "把日期或迭代映射到时间线，在图中调整排期。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["项目管理", "Projects v2", "Roadmap", "Date fields", "Markers"]
sources:
  - title: "GitHub Docs · 自定义路线图布局"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-roadmap-layout"
  - title: "GitHub Docs · 更改视图的布局"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/changing-the-layout-of-a-view"
---

# 路线图条形与日期标记

1. 在项目中打开 **View → Layout → Roadmap**。左侧保留条目列表，上方横向显示时间刻度。

2. 点右上 **Date fields**，选择开始与目标日期字段或迭代，决定条目在图中的位置。

3. 缺字段时在菜单中用 **New field** 新建。出现空行时先核对绑定的字段。

![Start → 起始日 · 持续时间 → 拖动整条 · Target → 目标日](./assets/roadmap.svg)

4. 使用两个可编辑的日期字段时，拖动条形一端只改一个日期，拖动整条则同步平移起止日。

5. 点 **Markers** 叠加里程碑或迭代边界。标记仅提供日期参照，不修改条目时长。

6. 调整时间刻度可扩大可见范围。保存视图设置后可共享。移动条目会更新各布局共用的字段。
