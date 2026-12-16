---
name: tableau-geocoding-territories
title: "地理角色、位置歧义与自定义区域"
description: "借助上级地理信息消除地名歧义，将识别出的区域合成可复用边界。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["地理角色", "编辑位置", "区域"]
sources:
  - title: "Tableau · 分配地理角色"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/maps_geographicroles.htm"
  - title: "Tableau · 编辑未知或不明确的位置"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/maps_editlocation.htm"
  - title: "Tableau · 在地图上创建领地"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/maps_custom_territories.htm"
---

# 地理角色、位置歧义与自定义区域

地理角色将字段值与 Tableau 地理编码库关联，地理组可合并内部边界。

1. 在**数据**窗格打开字段图标菜单，在**地理角色**选实际层级。双击字段，利用生成的经纬度制图。

2. 地名重复时将国家和省级字段放到**详细信息**。选**地图 → 编辑位置**，用字段或固定位置指定上级地理范围。

![地理角色 · 编辑位置 · 区域](./assets/controls.svg)

3. 单击未知位置指示器查看未匹配名称。选择已识别的匹配项，或通过**输入纬度和经度**定位已知点。

4. 建立面状区域时在地理维度选**创建 → 组**。合并相邻成员，将组放到**地图**标记的**详细信息**，移除更细的维度即可合并边界。
