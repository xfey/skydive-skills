---
name: numbers-shape-operations
title: "组合形状与可编辑路径"
description: "裁切重叠区域，拆分矢量组件并编辑各个点。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["使可以编辑", "混合", "减少", "拆分"]
sources:
  - title: "在 Mac 上的 Numbers 表格中添加和编辑形状 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan1a3d942c9/mac"
  - title: "在 Mac 上的 Numbers 表格中合并或拆分形状 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan19969c3e5/mac"
  - title: "在 Mac 上的 Numbers 表格中给对象分层、分组以及锁定对象 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan7fb86b731/mac"
---

# 组合形状与可编辑路径

裁切重叠区域，拆分矢量组件并编辑各个点。

1. 点按工具栏的**形状**，插入两个形状。移动至重叠后按住 ⇧ 点按两者。在格式边栏打开**排列**标签。

2. 在底部选取**混合**保留整个轮廓，或选取**交叉**仅保留公共区域。**排除**会移除重叠区域，保留两侧外部。

3. **减少**用上层形状裁切下层。组合前用**最前**或**最后**交换叠放次序，可改变被裁切的区域。

![混合 → A ∪ B → 两个形状 · 交叉 → A ∩ B → 重叠部分 · 减少 → A − B → 上层裁下层](./assets/diagram.svg)

4. 对于有独立部分的形状或 SVG，若命令可用，选取`格式 > 形状和线条 > 拆分`。若各部分仍一起移动，可取消成组。

5. 选择形状，选取`格式 > 形状和线条 > 使可以编辑`。拖移点来改变轮廓。编辑前按 ⌘D 复制即可保留原几何形状。
