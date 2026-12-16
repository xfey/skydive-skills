---
name: gimp-smudge-flow
title: "涂抹流量与局部模糊"
description: "混合邻近色、带入前景色或局部柔化细节。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["涂抹", "起始色", "拖动颜色", "局部模糊", "绘画文字"]
sources:
  - title: "GIMP 3.0 — 涂抹"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-smudge.html"
  - title: "GIMP 3.0 — Blur/Sharpen"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-convolve.html"
---

# 涂抹流量与局部模糊

涂抹沿笔触搬运颜色。模糊对邻近像素求平均，没有定向搬运。

`工具 > 绘画工具 > 涂抹`，快捷键 **S**

1. 流量为 **0** 时从要带走的颜色拖向邻近像素。提高速率加强传递。
2. 提高流量可加入前景色。另起一笔重新取得初始样本。
3. 靠近透明边缘时启用防擦除选项，限制透明通道损失。

![起始色 · 拖动颜色 · 局部模糊](./assets/diagram.svg)

4. 只需柔化时切到`工具 > 绘画工具 > 模糊/锐化`（**Shift+U**），选择模糊。
5. 以低速率短笔触处理。谨慎切换到锐化，重复锐化会放大噪点和光晕。
