---
name: powertoys-color-formats
title: "编辑颜色选取器格式与剪贴板语法"
description: "选择默认颜色表示法，并用通道变量构建可复用的格式。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["颜色选取器", "HEX", "RGB", "HSL", "CMYK", "OKLCH"]
sources:
  - title: "颜色选取器 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/color-picker"
  - title: "ColorFormatHelper.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/common/ManagedCommon/ColorFormatHelper.cs"
---

# 编辑颜色选取器格式与剪贴板语法

选择默认颜色表示法，并用通道变量构建可复用的格式。

1. 打开 **PowerToys 设置 > 颜色选取器 > 默认颜色格式**。初始值为 HEX，决定按 **Win+Shift+C** 取色后复制的格式。

2. 在**颜色格式**中启用 RGB、HSL、CMYK 或 OKLCH，增加编辑器中的可用行。用 **… > 上移 / 下移** 调整顺序。

3. 选择**添加自定义颜色格式**，命名并输入 `#%ReX%GrX%BlX`。大写 `X` 让每个通道使用两位大写十六进制，小写 `x` 使用小写。

![红色通道 — %ReX → FF → 绿色通道 — %GrX → 80 → 蓝色通道 — %BlX → 00](./assets/diagram.svg)

4. 十进制通道可用 `rgb(%Re, %Gr, %Bl)`。OKLCH 的亮度、色度与色相分别使用 `%Lo`、`%Oc` 和 `%Oh`。

5. 复制编辑器中的指定行不会改变默认格式。即使选择感知颜色格式，颜色选取器也不支持广色域和 HDR 取样。
