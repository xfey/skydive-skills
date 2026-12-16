---
name: excel-let-lambda-tier-fee
title: "LET 与 LAMBDA：局部变量与工作簿自定义函数"
description: "用 LET 保存中间结果，就地测试 LAMBDA 参数顺序，再通过定义名称注册函数。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [LET, LAMBDA, 定义名称, 参数绑定]
sources:
  - title: "LET 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/let-function"
  - title: "LAMBDA 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/lambda-function"
  - title: "Excel LAMBDA function | Exceljet"
    url: "https://exceljet.net/functions/lambda-function"
  - title: "Excel 中的键盘快捷方式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/excel/keyboard-shortcuts-in-excel"
---

# LET 与 LAMBDA：局部变量与工作簿自定义函数

LET 在公式内部定义变量，LAMBDA 通过参数接收外部输入。示例先将输入值超过 1 的部分向上取整，再乘以系数并加上常数。

1. 在 B2 试算 `=LET(extra,MAX(0,A2-1),8+ROUNDUP(extra,0)*3)`。最后一个参数返回结果。若 A2 为 2.2，`extra` 为 1.2。

2. 改为 `=LAMBDA(val,base,rate,LET(extra,MAX(0,val-1),base+ROUNDUP(extra,0)*rate))(A2,8,3)`。末尾括号传入测试参数。
3. 选 `公式 > 定义名称`。名称填 **StepValue**，范围选 **工作簿**。在 **引用位置** 粘贴公式，保留 LAMBDA 的右括号，删去末尾 `(A2,8,3)`。 Mac 可按 **Cmd+F3** 直接打开 **定义名称**。

![LET 为中间计算结果命名](./assets/lambda.svg)

4. D1 填 8，E1 填 3。B2 输入 `=StepValue(A2,$D$1,$E$1)` 并向下填充。

5. 用 1 和 1.01 检查进位边界。单元格内未调用的 LAMBDA 会显示 `#CALC!`。

![输入跨过阈值时 LAMBDA 返回值发生变化](./assets/let-lambda-tier-fee.svg)
