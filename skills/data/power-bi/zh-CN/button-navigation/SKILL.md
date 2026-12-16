---
name: power-bi-button-navigation
title: "页面导航器与动态按钮目标"
description: "选择自动页面链接、书签组或由度量值决定的跳转目标。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["页面导航", "书签导航器", "按钮操作"]
sources:
  - title: "创建页面和书签导航器 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/button-navigators"
  - title: "在 Power BI 报表中创建和配置按钮 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/desktop-buttons"
---

# 页面导航器与动态按钮目标

导航器维护一组链接，单独的按钮每次触发一个操作。

1. 选**插入 → 按钮 → 导航器 → 页面导航器**。页面改名或调序时，按钮标签和顺序会同步更新。

2. 在导航器格式设置中选择要包含的页。调整网格方向，为选中状态设置不同填充色。

![导航目标的确定方式](./assets/controls.svg)

3. 一组已保存的状态可用**书签导航器**。限定到一个书签组可排除无关的重置操作。

4. 单个按钮用**插入 → 按钮 → 空白**，开启**操作**，类型选**页面导航**。指定**目标**，或用 **fx** 绑定返回准确页名的文本度量值。

5. 如用独立页面列表，可写 `SELECTEDVALUE(Pages[Name], "目录")` 指定备用页，报表中须有“目录”页。编辑时按住 `Ctrl` 单击。
