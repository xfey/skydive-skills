---
name: acrobat-field-calculations
title: "计算模式、验证与字段计算顺序"
description: "选用内置运算、简化表示法或计算脚本，按依赖关系排列字段。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["计算", "简化字段表示法", "验证", "格式", "JavaScript"]
sources:
  - title: "配置用于计算的表单字段"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/work-with-pdf-forms/customize-form-fields/set-calculation-fields.html"
  - title: "字段格式设置选项"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/work-with-pdf-forms/customize-form-fields/field-formatting.html"
  - title: "PDF 表单首选项"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/work-with-pdf-forms/explore-basics/preferences.html"
---

# 计算模式、验证与字段计算顺序

选用内置运算、简化表示法或计算脚本，按依赖关系排列字段。

1. 在`所有工具 > 准备表单`打开输入字段的**属性 > 格式 > 数值**设置显示精度。**验证 > 字段值在范围内**限制可接受的输入。显示两位小数不改变实际计算精度。

2. 结果字段选**计算 > 值为**，选求和或乘积，再用**挑选**指定源字段。混合运算选**简化字段表示法 > 编辑**，输入 `Qty * Rate + Tax`，前面不加等号。

![Qty × Rate → 3 × 20 · 小计 Subtotal → 60 · 小计加税额 → 60 + 6 → 66](./assets/field-calculations.svg)

3. 条件逻辑用**自定义计算脚本 > 编辑**。输入为数值时，`event.value = Math.max(0, Number(this.getField("Qty").value))` 返回非负数量。名称需完全匹配，结果字段可设只读。

4. 在**字段 > 选项 > 设置字段计算顺序**中把小计移到总计之前。结果不刷新时检查**首选项 > 表单 > 自动计算字段值**。避免结果引用自身。
