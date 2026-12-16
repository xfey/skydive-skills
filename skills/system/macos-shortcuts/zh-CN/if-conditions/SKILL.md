---
name: macos-shortcuts-if-conditions
title: "如果、否则与多重条件"
description: "用任一或全部组合不同类型的条件，读取实际执行分支的输出。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["如果", "否则", "任一", "全部", "如果的结果"]
sources:
  - title: "使用“如果”操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd83dcd1b51/7.0/mac/26"
  - title: "调整变量 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apda36b9018b/7.0/mac/26"
---

# 如果、否则与多重条件

用任一或全部组合不同类型的条件，读取实际执行分支的输出。

1. 添加**如果**，点按输入并选择变量。如果条件菜单对数字显示文本比较，点按记号的**类型**进行调整。

2. 点按**条件**。文本可选**包含**和**是**，数字可选**大于**和**介于**。

3. 点按 **+**，再点**条件**，填写下一项比较。**任一**只需一项成立，**全部**要求每项成立。

![条件 — 8 > 5   •   8 < 7 · 任一 — 如果 → 真 · 全部 — 否则 → 假](./assets/diagram.svg)

4. 将真分支放在**否则**之前，假分支放在其后。若两组比较的逻辑不同，可嵌套另一个**如果**。

5. 在**结束如果**之后选取**如果的结果**。实际路径的最后一个输出决定此值，两个分支宜返回兼容类型。
