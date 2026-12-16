---
name: github-web-project-layouts
title: "表格与看板布局控制"
description: "以可编辑表格或按字段分列的卡片查看同一项目。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["项目管理", "Projects v2", "Board", "Table", "Column field"]
sources:
  - title: "GitHub Docs · 更改视图的布局"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/changing-the-layout-of-a-view"
  - title: "GitHub Docs · 自定义板布局"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-board-layout"
  - title: "GitHub Docs · 管理视图"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/managing-your-views"
---

# 表格与看板布局控制

1. 在项目筛选栏旁点 **View**，在 **Layout** 下选 **Table**、**Board** 或 **Roadmap**。各视图共用同一批条目。

2. 用 **Table** 逐行比较字段值。拖动表头改变列顺序，隐藏本视图不用的字段。

3. 在 **Board** 打开 **View → Column field**，选择单选或迭代字段，按其选项分列。

![Todo → 未开始 · In progress → 进行中 · Done → 已完成](./assets/project-layouts.svg)

4. 跨列拖动卡片会把目标列的值写入该项，其他视图也会显示这一变化。

5. 用 **View → Fields** 设置卡片详情。列菜单的 **Set column limit** 可在数量超限时给出视觉提示。

6. 选项卡旁的圆点表示视图设置未保存。点 **Save changes** 共享布局。条目内容的修改会独立生效。
