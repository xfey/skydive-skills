---
name: gws-map-lambda
title: "MAP 与 LAMBDA 逐项计算"
description: "为每个数组绑定一个参数，对相同位置的值执行自定义表达式。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 表格", "MAP", "LAMBDA"]
sources:
  - title: "MAP 函数"
    url: "https://support.google.com/docs/answer/12568985?hl=zh-Hans"
  - title: "LAMBDA 函数"
    url: "https://support.google.com/docs/answer/12508718?hl=zh-Hans"
---

# MAP 与 LAMBDA 逐项计算

**Google 表格 → 空白单元格 → MAP(数组, LAMBDA(名称, 表达式))**

- 用 `=LAMBDA(n,n*2)(4)` 测试独立函数。末尾的 `(4)` 提供输入，结果为 8。

- `=MAP(A2:A10,LAMBDA(n,n*2))` 自动逐项提供输入。放入 MAP 后省去末尾的调用括号。

- `=MAP(A2:A10,B2:B10,LAMBDA(x,y,MAX(x,y)))` 返回每对数中的较大者。直接用 `MAX(A2:B10)` 则只返回整个区域的最大值。

![行号 / x / y / MAX(x,y) · 2 / 4 / 8 / 8 · 3 / 6 / 2 / 6 · 4 / 3 / 3 / 3](./assets/diagram.svg)

- 输入数组的尺寸须相同。LAMBDA 按输入顺序为每个数组写一个参数名，最后写表达式。

- 可以用 `qty` 命名，不能用 `A1` 这样的单元格地址。表达式内可用 `IF(x="","",…)` 跳过空值。

- 每个位置只能返回一个值。若计算会产生嵌套数组，可用 `TEXTJOIN` 将多个片段合成文本。
