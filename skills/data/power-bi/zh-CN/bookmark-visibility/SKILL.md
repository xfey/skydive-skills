---
name: power-bi-bookmark-visibility
title: "书签与选择窗格的显隐切换"
description: "用按钮切换图层，同时保留读者的切片器选择。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["书签", "选择窗格", "所选视觉对象", "按钮"]
sources:
  - title: "在 Power BI 中创建报表书签以共享见解和创建情景 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/desktop-bookmarks"
  - title: "在 Power BI 报表中创建和配置按钮 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/desktop-buttons"
  - title: "Power BI Desktop 中的键盘快捷方式 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/desktop-accessibility-keyboard-shortcuts"
---

# 书签与选择窗格的显隐切换

书签可记录全部或所选视觉对象的指定属性，可见性和数据状态可以分开恢复。

1. 打开**视图 → 书签**和**视图 → 选择**。重命名两个图层，用眼睛图标显示其一并隐藏另一个。

2. 在选择窗格按住 `Ctrl` 选中两个图层。在**书签**中点**添加**，命名状态，再选 **… → 所选视觉对象**。

![书签捕获设置](./assets/controls.svg)

3. 保留**显示**，取消**数据**以保留切片器选择，取消**当前页**以免跳页。确保两个图层均已选中，再点**更新**。

4. 反转可见性，以相同范围添加第二个书签。**所有视觉对象**会连带其他对象，隐藏的切片器仍参与筛选。

5. 选**插入 → 按钮 → 空白**。开启**操作**，类型选**书签**，各切换按钮指向相反状态。Desktop 中按住 `Ctrl` 单击触发。
