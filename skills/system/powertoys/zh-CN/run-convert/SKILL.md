---
name: powertoys-run-convert
title: "在 PowerToys Run 中计算与换算单位"
description: "计算表达式、换算尺寸并处理区域数字分隔符。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["PowerToys Run", "计算器", "单位转换器"]
sources:
  - title: "PowerToys Run · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/run"
---

# 在 PowerToys Run 中计算与换算单位

计算表达式、换算尺寸并处理区域数字分隔符。

1. 按 **Alt+Space** 并用 `=` 限定**计算器**。`= 2(3+4)` 使用隐式乘法，`= sqrt(256)` 计算平方根。

2. 用 `ceil(2.3)`、`floor(2.3)` 和 `round(2.3)` 分别向上、向下或就近取整。

3. 输入 `%% 10 ft to m` 调用**单位转换器**。分隔词也可用 `in`。不便输入上标时，平方米可写成 `sqm`。

![计算器 — = 2(3+4) → 14 → 单位转换 — %% 10 ft to m → 结果 — 3.048 米](./assets/diagram.svg)

4. 两个插件都读取系统区域数字格式。即使 Windows 界面为中文，单位名称与缩写仍使用英文。

5. 若系统用逗号作小数点而粘贴的数字使用句点，可在 **PowerToys 设置 > PowerToys Run > 插件 > 计算器**选择美式数字格式。
