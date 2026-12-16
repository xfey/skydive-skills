---
name: qgis-topology-repair
title: "拓扑检查器规则与几何修正"
description: "区分要素间空隙与无效环，并选择几何修正方式。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["拓扑检查器", "检查有效性", "修正几何图形", "重叠", "空隙"]
sources:
  - title: "QGIS 3.44 · 拓扑检查器"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/plugins/core_plugins/plugins_topology_checker.html"
  - title: "QGIS 3.44 · 矢量几何"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing_algs/qgis/vectorgeometry.html#fix-geometries"
---

# 拓扑检查器规则与几何修正

两个有效面仍可能互相重叠。邻接关系与单个要素的有效性要分别检查。

1. 在 **插件 → 管理并安装插件** 中启用 **拓扑检查器**。从 **矢量** 菜单打开面板，配置面图层并加 **不允许重叠** 或 **不允许有空隙** 规则。

2. 执行检查，双击错误定位。用捕捉和拓扑编辑修整共边，并区分应保留的孔洞与意外空隙。

![错误类型](./assets/controls.svg)

3. 在 **数据处理 → 工具箱** 运行 **检查有效性** 找出单个几何的缺陷。按错误点查自相交，对受影响的图层运行 **修正几何图形**。

4. **线稿** 将环边打断成节点再重构多边形。**结构** 按外壳和孔洞重建，要求环的角色正确。输出可能是多部件，对结果再次检查邻接规则。
