---
name: gimp-clone-alignment
title: "克隆源的对齐与合并取样"
description: "让连续笔触保持来源偏移，或每一笔回到原采样点。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["克隆", "位样合并", "已对齐", "已记录", "固定"]
sources:
  - title: "GIMP 3.0 — 克隆"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-clone.html"
  - title: "GIMP 3.0 — 复原"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-heal.html"
---

# 克隆源的对齐与合并取样

克隆直接复制源像素。十字标记指示下一次落笔所取的区域。

`工具 > 绘画工具 > 克隆`，快捷键 **C**

1. 选图像来源。按 **Cmd**（Windows/Linux 为 **Ctrl**）点采样处，再到目标位置绘制。
2. 选**无**时每次起笔都回到采样原点。**已对齐**会跨笔触保持第一次的来源偏移。
3. 按对应坐标取样可在图层或图像间对位。固定模式持续取同一源点。

![来源点 · 偏移量 · 对齐笔触](./assets/diagram.svg)

4. 需独立修饰层时在来源上方新建透明图层，开启**位样合并**。隐藏不应参与取样的覆盖层。
5. 精确边界用较硬笔缘，渐变处用柔边。纹理明显重复前重新采样。
