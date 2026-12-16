---
name: rhino-object-snaps
title: "持续性、单次性与投影物件锁点"
description: "管理对象捕捉的目标类型，决定锁点是否保留高度。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["ShowOsnap", "ProjectOsnap", "Osnap", "物件锁点", "对象捕捉", "单次性物件锁点", "投影"]
sources:
  - title: "McNeel · Rhino 8 · 物件锁点"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/user_interface/object_snaps.htm"
  - title: "McNeel · Rhino 8 · 精确建模"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/user_interface/accurate_modeling.htm"
---

# 持续性、单次性与投影物件锁点

**物件锁点**面板 `_ShowOsnap` 保存持续性模式。鼠标标记显示下一个点来自哪种几何特征。

- 勾选**端点** End、**中点** Mid 或**交点** Int。**最近点** Near 沿曲线连续移动，**点** Point 可锁定点物件。

- **中心点** Cen 取圆心或弧心，**四分点** Quad 取象限点。确定直线起点后，**垂点** Perp 在目标上取垂足，**正切** Tan 取切点。

![持续性、单次性与投影物件锁点 · 端点 · 中点 · 交点 / 中心点 · 四分点 · 正切 / 投影](./assets/controls.svg)

- 右击某个复选框仅启用该项，再右击恢复。在提示指定点时按 Shift 单击复选框，或通过**工具 → 物件锁点**单次替代当前组合。**停用**可暂停持续性锁点。

- **投影** `_ProjectOsnap` 将锁点落在当前工作平面上。需要原始三维坐标时取消勾选。
