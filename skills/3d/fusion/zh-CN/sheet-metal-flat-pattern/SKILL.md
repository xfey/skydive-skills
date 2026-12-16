---
name: fusion-sheet-metal-flat-pattern
title: "展开编辑与展开模式 DXF 图层"
description: "在时间轴中跨折弯切割，导出制造轮廓并选择是否包含折弯线。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["展开", "重新折叠", "展开模式", "DXF"]
sources:
  - title: "Autodesk Fusion · 展开钣金实体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sheet-Metal/files/GUID-5125C823-D9CC-4086-93E0-8A2D6EB5E55B.htm"
  - title: "Autodesk Fusion · 钣金展开模式"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sheet-Metal/files/GUID-121F6E58-0459-4552-85EF-319F44324AE6.htm"
  - title: "Autodesk Fusion · 在钣金中使用展开模式"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sheet-Metal/files/GUID-7EBD9424-C264-4B0B-9655-811454A922E9.htm"
  - title: "Autodesk Fusion · 将展开模式导出为 DXF"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sheet-Metal/files/GUID-9C211F95-7739-460F-BCA4-100AF6A444A2.htm"
---

# 展开编辑与展开模式 DXF 图层

**展开**进入临时建模状态。**展开模式**维护单独的展开表示，供制造输出使用。

- **钣金 → 修改 → 展开**先选固定面，再选亮显的折弯。用**选择所有折弯**展开整个实体，或仅选编辑需要跨过的折弯。

- 在展开板上创建孔或拉伸剪切。点**重新折叠**把编辑带回折叠模型，时间轴记录这一过程。

![钣金的两种展开方式](./assets/controls.svg)

- **创建 → 创建展开模式**用固定面确定方向。在浏览器激活展开模式。折叠模型变化后可选**更新展开模式**。

- **导出 DXF**将轮廓、折弯**中心线**与**范围线**分层。只需轮廓时取消两类折弯线。**将样条曲线转换为多段线**时，**公差**限定最大偏差。
