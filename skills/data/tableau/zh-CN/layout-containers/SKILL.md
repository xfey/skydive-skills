---
name: tableau-layout-containers
title: "平铺布局容器、固定尺寸与内外边距"
description: "嵌套水平和垂直容器，分配同级视图并分别调整内外间距。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["水平", "垂直", "项目分层结构", "边距"]
sources:
  - title: "Tableau · 设置仪表板大小和布局"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/dashboards_organize_floatingandtiled.htm"
  - title: "Tableau · 设置仪表板对象的格式"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/Formatting_Dashboard_Objects.htm"
  - title: "Tableau · 创建仪表板"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/dashboards_create.htm"
---

# 平铺布局容器、固定尺寸与内外边距

平铺对象与同级对象共享空间。水平容器左右排列子项，垂直容器上下排列子项。

1. 在**仪表板 → 对象**下选**平铺**。拖入**垂直**容器放置标题与主体，再将**水平**容器拖到内部标题下方。

2. 在**布局 → 项目分层结构**选中父容器查看轮廓，将工作表拖入轮廓内。用父容器的**均匀分布**使同级对象等宽或等高。

![垂直 · 水平 · 边距](./assets/controls.svg)

3. 预留固定区域时，在水平容器的子项上固定宽度，或在垂直容器的子项上固定高度。保留一个可伸缩的同级对象吸收剩余空间。

4. 在**布局**中，**外边距**控制边框与相邻对象的距离，**内边距**控制内容与边框的距离。取消各边联动可分别指定数值。
