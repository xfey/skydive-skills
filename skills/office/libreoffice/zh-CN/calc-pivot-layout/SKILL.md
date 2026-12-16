---
name: libreoffice-calc-pivot-layout
title: "数据透视表布局与汇总函数"
description: "布置行列字段，指定汇总方式与输出位置。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "数据透视表", "DataPilot", "数据字段"]
sources:
  - title: "创建数据透视表"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/datapilot_createtable.html"
  - title: "编辑透视表"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/datapilot_edittable.html"
  - title: "数据字段"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/12090105.html"
---

# 数据透视表布局与汇总函数

选中含列标题的数据，选择`数据 > 数据透视表 > 插入或编辑`。旧版名称为 **DataPilot**。

1. 选当前区域。各源列应有不同标题，已有的小计行应排除在源数据外。

2. 将分类字段拖到**行字段**与**列字段**。同一方向放入多个字段会按次序嵌套分组。

![行字段 · 列字段 · 数据字段](./assets/calc-pivot-layout.svg)

3. 把度量列拖入**数据字段**，双击选择求和、计数等函数。数值中混入文字可能改变默认汇总方式。

4. 把字段拖入**筛选器**可在结果上方添加选择框。选择空白输出区域。右击结果打开**属性**可重排字段。
