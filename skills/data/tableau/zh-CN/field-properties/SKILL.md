---
name: tableau-field-properties
title: "数据窗格中的角色、别名与默认属性"
description: "分别控制字段名称、成员标签、显示角色与新视图的默认行为。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["别名", "默认属性", "图像角色", "文件夹"]
sources:
  - title: "Tableau · 在“数据”窗格中组织和自定义字段"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/datafields_dwfeatures.htm"
  - title: "Tableau · 编辑字段的默认设置和属性"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/datafields_fieldproperties.htm"
  - title: "Tableau · 在视图中创建别名以重命名成员"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/datafields_fieldproperties_aliases_ex1editing.htm"
  - title: "Tableau · 将 Web 图像动态添加到工作表"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/image_role.htm"
---

# 数据窗格中的角色、别名与默认属性

**数据**窗格保存工作簿可复用的字段设置。重命名字段会改变各工作表中的字段标题。

1. 从窗格菜单选择**按文件夹分组**。对所选字段使用**文件夹 → 创建文件夹**整理字段，表间关系保持不变。

2. 右键单击离散维度并选**别名**，编辑成员的显示值。用于匹配的源键保持原样。

![别名 · 聚合 · 图像角色](./assets/controls.svg)

3. 在**默认属性**中为度量选**聚合**，为维度选**排序**。通过**数字格式**统一单位。已有字段胶囊可单独覆盖默认值。

4. 若离散维度存放网络图片直链，可选**图像角色 → URL**。拖到**行**或**列**生成图片标题，在旁边保留说明文字字段。
