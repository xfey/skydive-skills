---
name: qgis-web-map-services
title: "XYZ 切片、WMS 图像与 WFS 要素"
description: "根据请求方式、几何需求和服务限制选择网络图层。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["XYZ 切片", "WMS", "WFS", "浏览器", "新建连接"]
sources:
  - title: "QGIS 3.44 · 打开数据"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/managing_data_source/opening_data.html"
  - title: "QGIS 3.44 · OGC 客户端"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_ogc/ogc_client_support.html#wms-wmts-client"
---

# XYZ 切片、WMS 图像与 WFS 要素

切片、地图图像和要素响应在画布中支持的操作不同。

1. 在 **浏览器** 中右键 **XYZ切片 → 新建连接**。按服务要求填写含 `{z}/{x}/{y}` 的网址模板，并匹配服务的缩放级别范围。

2. 按 **⌘L**（**Ctrl+L**），选 **WMS/WMTS**。用服务能力地址新建连接，点 **连接**，选择图层、图像格式和服务支持的 CRS。PNG 可保留透明度。

![服务响应](./assets/controls.svg)

3. WMS 按请求范围绘图，WMTS 提供固定的切片矩阵。WMS 能否返回识别结果取决于服务器是否支持 `GetFeatureInfo`。

4. 需要几何时用 **图层 → 添加图层 → 添加 WFS / OGC API - 要素图层**。连接后选要素类型。范围过滤和服务分页上限影响返回的记录数。
