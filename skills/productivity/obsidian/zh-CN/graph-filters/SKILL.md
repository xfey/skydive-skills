---
name: obsidian-graph-filters
title: "全局与局部关系图谱、深度和颜色组"
description: "用查询筛选节点，追踪链接方向，调整重叠颜色规则的优先级。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["关系图谱", "局部关系图谱", "深度", "颜色组"]
sources:
  - title: "Obsidian 帮助 · 关系图谱"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E5%85%B3%E7%B3%BB%E5%9B%BE%E8%B0%B1.md"
  - title: "Obsidian 帮助 · 搜索"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E6%90%9C%E7%B4%A2.md"
  - title: "Obsidian 帮助 · 标签页"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%94%A8%E6%88%B7%E7%95%8C%E9%9D%A2/%E6%A0%87%E7%AD%BE%E9%A1%B5.md"
---

# 全局与局部关系图谱、深度和颜色组

全局图谱覆盖整个仓库，局部图谱以一篇笔记为中心，按链接步数展开。

1. 启用`设置 > 核心插件 > 关系图谱`。按 `⌘G`（`Ctrl+G`）执行**查看关系图谱**查看全库，或按 `⌘P`（`Ctrl+P`）执行**打开局部关系图**查看当前笔记。

2. 在局部**筛选**中，将**深度**设为 1 显示直接相邻节点，设为 2 再扩展一层。可分别开关**反向链接**、**正向链接**和**其他节点间的链接**。

![链接步数与按查询着色](./assets/graph-filters.svg)

3. 在**搜索文件…**中用 `-path:"archive/"` 排除路径。通过**标签**、**附件**、**仅显示已创建的笔记**和**孤立文件**控制额外节点。

4. 点`颜色组 > 新建颜色组`，输入 `tag:#parent` 等查询并点击圆点选色。拖动规则排序，将精确条件放在宽泛条件上方。
