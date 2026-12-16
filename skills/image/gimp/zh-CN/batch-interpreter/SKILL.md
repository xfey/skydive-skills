---
name: gimp-batch-interpreter
title: "批处理解释器查询与试运行"
description: "交互验证批处理表达式，明确指定执行它的解释器。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["程序浏览器", "Script-Fu", "批处理", "plug-in-script-fu-eval", "输出自动化"]
sources:
  - title: "GIMP 3.0 — The Procedure Browser"
    url: "https://docs.gimp.org/3.0/zh_CN/plug-in-dbbrowser.html"
  - title: "GIMP 3.0 — The “Script-Fu” Submenu"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filters-script-fu.html"
  - title: "GIMP - gimp Man Page"
    url: "https://www.gimp.org/man/gimp.html"
---

# 批处理解释器查询与试运行

批处理在没有交互编辑窗口时执行命令。程序浏览器可查本机提供的解释器。

`帮助 > 程序浏览器`

1. 搜索 **plug-in-script-fu-eval** 并查看说明。Scheme 批处理使用这个完整的过程标识。
2. 打开`滤镜 > 开发 > Script-Fu > Script-Fu 控制台`，先测试 `(gimp-version)`，再交给新进程。
3. 在终端输入本机 GIMP 可执行文件路径，后接 `-n -i --batch-interpreter=plug-in-script-fu-eval -b "(gimp-version)" --quit`。

![解释器 · 试运行 · 批量输入](./assets/diagram.svg)

4. 其中 **-n** 创建独立实例，**-i** 隐藏界面，**-b** 提供一条表达式。示例只查询版本，不写文件。
5. 重复处理前先查非交互参数。为每个文件明确输入和输出路径，检查进程报错后再扩大批量。
