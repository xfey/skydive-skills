---
name: affinity-designer-boolean-compounds
title: "实时复合与布尔分割"
description: "让布尔运算对象保持可编辑，或把交叠区域拆成独立片段。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["添加", "扣减", "交叉", "异或", "分割", "创建复合"]
sources:
  - title: "Affinity Designer 2 · 创建复合"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ObjectControl/compound.html"
  - title: "Affinity Designer 2 · 使用布尔运算连接对象"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ObjectControl/join.html"
  - title: "Affinity Designer 2 · 切割对象"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ObjectControl/cutting.html"
---

# 实时复合与布尔分割

让布尔运算对象保持可编辑，或把交叠区域拆成独立片段。

1. 选择交叠对象，按 **⌥**（**Alt**）单击工具栏的**添加**、**扣减**、**交叉**或**异或**。也可用**图层 > 创建复合**让全部对象从添加模式开始。

2. **添加**合并区域，**扣减**用上层对象切去下层形状，**交叉**只保留公共区域，**异或**清空两个形状的交叠部分。初始样式取自最下方对象。

![实时复合与布尔分割 · 添加 · 扣减 · 交叉](./assets/controls.svg)

3. 在**图层**面板展开复合，编辑子对象或单击模式图标更换运算。拖入其他形状即可追加。**图层 > 释放复合**还原独立对象。

4. 直接执行**图层 > 几何**中的运算会固定结果。**分割**生成独立对象，交叠区沿用上层颜色。分割时按住 **⌥**（**Alt**）可保留被切开的切割曲线。分割没有实时复合模式。
