---
name: gimp-python-fu-console
title: "Python-Fu 控制台与已打开图像对象"
description: "用 GIMP 3 的 Python 绑定检查图像和过程调用。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["Python 控制台", "Python-Fu", "Python 3", "Gimp.get_images", "PDB"]
sources:
  - title: "GIMP 3.0 — The “Python-Fu” Submenu"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filters-python-fu.html"
  - title: "GIMP 3.0 — A Python plug-in writing Tutorial"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-using-python-plug-in-tutorial.html"
  - title: "Gimp.get_images"
    url: "https://developer.gimp.org/api/3.0/libgimp/func.get_images.html"
---

# Python-Fu 控制台与已打开图像对象

Python 控制台在 GIMP 内运行，可直接使用 Gimp 命名空间。是否提供取决于 Python 插件包。

`滤镜 > 开发 > Python-Fu > Python 控制台`

1. 在提示符输入 `Gimp.version()`。GIMP 3.0 使用 Python 3 语法，旧版 2.10 的 gimpfu 示例需要移植。
2. 运行 `images = Gimp.get_images()`，再执行 `len(images)`。空列表表示当前未打开图像。
3. 输入 `[im.get_name() for im in images]` 列出名称，无需依赖窗口顺序，也不会修改文件。

![Python 提示符 · 打开的图像 · 名称列表](./assets/diagram.svg)

4. 点**浏览**查看过程，用**应用**插入生成的 Python 调用。按要求把占位符换成相应对象。
5. 可保存控制台记录以供参考。要在脚本中复用语句，先去掉记录里的提示符和输出结果。
