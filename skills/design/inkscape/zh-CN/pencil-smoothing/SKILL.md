---
name: inkscape-pencil-smoothing
title: "徒手平滑与草图平均"
description: "通过拟合、重复落笔与压力控制徒手线条细节。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["铅笔工具", "平滑度", "草图模式", "压力"]
sources:
  - title: "Inkscape · 入门指南 · The Pencil Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/pencil-tool.html"
  - title: "Inkscape · 1.4.2 源码 · pencil-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/pencil-tool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 徒手平滑与草图平均

通过拟合、重复落笔与压力控制徒手线条细节。

1. 选择**铅笔工具 (P)**。提高**平滑度**可减少转折，降低则保留细小动作。设置影响下一笔。

2. 按住 **⌥**（**Alt**）沿同一方向反复描画，松开修饰键完成平均后的草图。

![徒手平滑与草图平均 · 原始笔迹 · 草图平均 · 压力宽度](./assets/controls.svg)

3. 配合压感设备开启压力输入，设置最小与最大压力对应的宽度。下限大于零可让轻触保持可见。

4. 用 **N** 区分中心线节点与实时宽度柄。先调整拟合，再将结果转换成固定轮廓。
