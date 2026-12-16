---
name: powerpoint-merge-shapes
title: "合并形状与选择顺序"
description: "用布尔运算挖空、提取重叠部分或生成可独立编辑的碎片。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [合并形状, 结合, 组合, 拆分, 相交, 剪除]
sources:
  - title: "通过组合和合并形状来绘制图片 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/draw-a-picture-by-combining-and-merging-shapes"
---

# 合并形状与选择顺序

先选底形 A，再按 Shift 单击裁切形 B。要保留原始路径，合并前按 ⌘D（Windows 为 Ctrl+D）复制一对。

1. 打开`形状格式 > 合并形状`。**结合**将两个轮廓合为整体。**组合**挖空交叠区域，两个外围区域仍属于同一形状。

2. **拆分**沿交界线切成独立形状，单击空白处后即可单选碎片移动或删除。**相交**只保留重叠区域。

![结合 (A ∪ B)，组合 (A △ B)，拆分 (3 块)，相交 (A ∩ B)，剪除 (A − B)](./assets/merge-shapes.svg)

3. **剪除**保留 A 减 B，交换选择顺序即可保留另一侧。B 完全位于 A 内部时会挖出孔洞。结果通常沿用第一个形状的格式。

4. `排列 > 组合`保留组内成员。合并后的单一路径无法用“取消组合”还原，可用**编辑顶点**修改轮廓。

5. 要居中挖孔，先选两形状，按**对齐所选对象**执行**左右居中**和**上下居中**。剪除前重新选择，先选外形。
