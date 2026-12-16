---
name: fusion-mesh-cleanup
title: "网格插入、修复与面数减少"
description: "指定导入单位、修复拓扑，并选择局部编辑、重新划分网格或简化。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["插入网格", "直接编辑", "减少", "修复"]
sources:
  - title: "Autodesk Fusion · 插入网格实体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Mesh/files/MESH-INSERT-MESH.htm"
  - title: "Autodesk Fusion · 修复网格实体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Mesh/files/MESH-REPAIR.htm"
  - title: "Autodesk Fusion · 直接编辑网格实体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Mesh/files/MESH-DIRECT-EDIT.htm"
  - title: "Autodesk Fusion · 对网格实体上的面重新划分网格"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Mesh/files/MESH-REMESH.htm"
  - title: "Autodesk Fusion · 减少网格实体上的面数"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Mesh/files/MESH-REDUCE.htm"
---

# 网格插入、修复与面数减少

**设计 → 网格 → 创建 → 插入网格**载入网格实体。将**单位类型**设为源单位，尤其是 STL。英寸和毫米混用会造成 25.4 倍比例差。

- **准备 → 修复**报告闭合状态、方向和体积。缺口用**闭合孔**，零散碎片可用**缝合和移除**。**重建**可能改变形状，可先预览。

- 参数化模式下用**修改 → 直接编辑**打开网格选择选项板。绘制选区、扩展到相连区域，局部使用**删除并填充**。**完成直接编辑**将修改集中到网格基础特征。

![网格拓扑变化](./assets/controls.svg)

- **修改 → 重新划分网格**重新分布三角面。**自适应**在弯曲处加密，**均匀**使尺寸接近。关键轮廓可启用保留锐边和保留边界。

- **修改 → 减少**可按**公差**限制偏差，按**面数**指定目标，或按**比例**指定保留百分比。25% 表示大约保留四分之一的面。
