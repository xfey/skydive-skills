---
name: excel-trace-evaluate-formula
title: "公式审核：追踪引用、追踪从属与公式求值"
description: "沿箭头追踪多级依赖，分步查看嵌套表达式和逻辑测试的求值过程。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [公式审核, 追踪引用单元格, 公式求值]
sources:
  - title: "显示公式与单元格之间的关系 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/display-the-relationships-between-formulas-and-cells"
  - title: "对嵌套公式进行分步求值 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/evaluate-a-nested-formula-one-step-at-a-time"
  - title: "Formula Auditing in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/examples/formula-auditing.html"
---

# 公式审核：追踪引用、追踪从属与公式求值

**追踪引用单元格** 显示输入来源，**公式求值** 展开运算顺序。边界测试示例为 A2 填 5，B2 填 20，C2 输入 `=A2*B2`，D2 输入 `=IF(C2>100,C2*90%,C2)`。

1. 选 D2，连续两次点 `公式 > 追踪引用单元格`。第一层指向来源 C2，第二层显示 A2、B2。

2. 选中 D2，点 `公式 > 公式求值`。连续点 **求值**，直到比较式显示 `100>100`。
3. 条件为 FALSE，IF 取 C2。若要检查乘法，重新开始，在首次带下划线的 C2 处点 **步入**，再点 **步出**。

![临界值决定 IF 执行哪个分支](./assets/trace-evaluate-formula.svg)

4. 将 D2 条件改为 `C2>=100`，结果变为 90。Mac 若无公式求值命令，可在空白单元格输入 `=C2>=100` 检查条件。

5. 选 C2，点 `公式 > 追踪从属单元格` 查看受影响的结果，最后点 **移去箭头**。
