---
name: gimp-script-fu-console
title: "Script-Fu 控制台与过程参数"
description: "测试 Scheme 表达式，从浏览器插入过程签名。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["Script-Fu 控制台", "Scheme", "程序浏览器", "PDB", "输出自动化"]
sources:
  - title: "GIMP 3.0 — The “Script-Fu” Submenu"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filters-script-fu.html"
  - title: "GIMP 3.0 — The Procedure Browser"
    url: "https://docs.gimp.org/3.0/zh_CN/plug-in-dbbrowser.html"
---

# Script-Fu 控制台与过程参数

控制台求值完整的 Scheme 表达式。浏览器提供已装版本的过程名和参数顺序。

`滤镜 > 开发 > Script-Fu > Script-Fu 控制台`

1. 输入 `(+ 2 3)` 并按 **Enter**，结果为 **5**。Scheme 运算符位于参数前面。
2. 点**浏览**搜索 **gimp-version**，查看返回值并确认不需要参数。
3. 点**应用**插入调用。运行 `(gimp-version)`，在输出区查看结果。

![表达式 · 过程查询 · 返回值](./assets/diagram.svg)

4. 带参数的过程要按所列类型把占位符换成实际值。字符串加引号，括号需成对。
5. 清空前可保存记录。3.0 接口有变化，使用 2.10 示例前到`帮助 > 程序浏览器`复核签名。
