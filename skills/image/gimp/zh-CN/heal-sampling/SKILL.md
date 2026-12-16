---
name: gimp-heal-sampling
title: "修复工具的纹理取样与边界控制"
description: "迁移局部纹理，让修复区域适应目标周围的色调。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["修复", "取样", "纹理", "融合边缘", "绘画文字"]
sources:
  - title: "GIMP 3.0 — 复原"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-heal.html"
  - title: "GIMP 3.0 — 克隆"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-clone.html"
---

# 修复工具的纹理取样与边界控制

修复会参考目标周围的像素。跨越强边界可能把错误的色调带入修复区。

`工具 > 绘画工具 > 修复`，快捷键 **H**

1. 在副本上操作，或另建透明修饰层并开启合并取样。
2. 按 **Cmd**（Windows/Linux 为 **Ctrl**）点击纹理尺度和方向相近的干净来源。
3. 笔刷略宽于待修区域。点涂一次，在 **100%** 查看色调衔接。

![取样 · 纹理 · 融合边缘](./assets/diagram.svg)

4. 不规则区域用短笔触并频繁换样，来源范围和笔刷都应避开无关边缘。
5. 清晰线条被抹糊时先用克隆（**C**）重建轮廓，再修复两侧纹理衔接。
