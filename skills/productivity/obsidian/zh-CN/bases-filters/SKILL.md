---
name: obsidian-bases-filters
title: "数据库筛选范围与嵌套逻辑组"
description: "设置共享条件，单独收窄某个视图，在图形控件与表达式之间切换。"
app: obsidian
app_name: "Obsidian"
app_version: "1.9+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["数据库", "添加筛选器组", "高级筛选"]
sources:
  - title: "Obsidian 帮助 · 视图"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Bases/%E8%A7%86%E5%9B%BE.md"
  - title: "Obsidian 帮助 · Bases 语法"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Bases/Bases%20%E8%AF%AD%E6%B3%95.md"
  - title: "Obsidian 帮助 · 函数"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Bases/%E5%87%BD%E6%95%B0.md"
---

# 数据库筛选范围与嵌套逻辑组

未筛选的数据库包含全库文件。每个视图的结果须同时满足共享条件和自身条件。

1. 启用`设置 > 核心插件 > 数据库`。在数据库顶部打开**筛选**，选择**所有视图**或**当前视图**，再点**添加筛选器**。

2. 依次选择属性、比较方式和值。可用运算符取决于属性类型。将**扩展名**限定为 `md` 可排除附件。

![全局条件与当前视图条件取交集](./assets/bases-filters.svg)

3. 用**添加筛选器组**嵌套规则。**满足以下所有条件**要求全部成立，**满足以下任意条件**要求至少一项成立，**不满足以下任何条件**排除命中任一项的文件。

4. 点代码图标进入**高级筛选**，可输入 `file.ext == "md" && file.hasTag("a")`。复杂函数可能需要简化后才能切回**简单筛选**。
