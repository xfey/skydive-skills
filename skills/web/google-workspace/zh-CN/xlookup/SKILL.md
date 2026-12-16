---
name: gws-xlookup
title: "XLOOKUP 精确、近似与逆向匹配"
description: "指定查找方向、缺失值和匹配方式，一次返回多列。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 表格", "XLOOKUP", "匹配模式"]
sources:
  - title: "XLOOKUP 函数"
    url: "https://support.google.com/docs/answer/12405947?hl=zh-Hans"
---

# XLOOKUP 精确、近似与逆向匹配

**Google 表格 → E2 填查找键 → F2 输入 XLOOKUP**

- `=XLOOKUP(E2,A2:A100,B2:C100,"Missing")` 在 A 列查找键，将匹配行的 B、C 值展开到 F、G 列。

- 用单列或单行作为查找范围。结果范围在匹配方向上的长度须一致，返回列可位于键列左侧。

- 第 4 个参数指定未命中时的返回值，省略则为 `#N/A`。判断键不存在前，先检查数字与文本类型是否一致。

![键 10 · 20 · 30 → 查找 24 · 匹配模式 −1 → 20 · 匹配模式 +1 → 30](./assets/diagram.svg)

- 第 5 个参数控制匹配。`0` 精确匹配，`-1` 未命中时取较小邻值，`1` 取较大邻值，`2` 启用通配符。

- `=XLOOKUP(E2,A2:A100,B2:B100,"Missing",0,-1)` 从末尾向前找。只有行按时间正序排列时，最后一条才代表最新记录。

- 二分查找时，第 6 个参数 `2` 要求键升序，`-2` 要求降序。未按对应顺序排列可能导致结果不可靠。
