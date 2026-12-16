---
name: libreoffice-calc-pivot-chart
title: "数据透视图与字段按钮"
description: "让图表跟随数据透视表并筛选显示的系列。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "数据透视图", "数据透视表", "字段按钮"]
sources:
  - title: "创建数据透视图"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/pivotchart_create.html"
  - title: "编辑数据透视图"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/pivotchart_edit.html"
  - title: "数据透视图更新"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/pivotchart_update.html"
---

# 数据透视图与字段按钮

先在数据透视表中单击，再选择`插入 > 图表`。Calc 会自动识别透视表来源。

1. 选择图表类型及标题。分类与系列取自透视表布局，向导会省略普通区域编辑。

2. 使用图表上的字段按钮选择或排除项目。关联透视表也会反映筛选结果。

![来源 · 数据透视表 · 数据透视图](./assets/calc-pivot-chart.svg)

3. 更改透视表行列字段可重排图表系列。双击图表可设置坐标轴和图例。

4. 底层记录变化后在透视表执行`数据 > 数据透视表 > 更新`。图表随汇总结果更新。
