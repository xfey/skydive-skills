---
name: capture-one-combine-masks
title: "可编辑蒙版的相加、相减与交集"
description: "16.7 起，多个蒙版组件可共用一个图层、一组调整和同一不透明度。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["组合蒙版", "相加", "相减", "交集", "Combine Masks", "Add", "Subtract", "Intersect"]
sources:
  - title: "Combine Masks"
    url: "https://support.captureone.com/hc/en-us/articles/31021514753053-Combine-Masks"
  - title: "Creating a Luma Range Mask"
    url: "https://support.captureone.com/hc/en-us/articles/360002622857-Creating-a-Luma-Range-Mask"
  - title: "AI Masking"
    url: "https://support.captureone.com/hc/en-us/articles/14055231933853-AI-Masking"
---

# 可编辑蒙版的相加、相减与交集

16.7 起，多个蒙版组件可共用一个图层、一组调整和同一不透明度。

1. 在**图层与蒙版**选已有图层，点**组合蒙版**，先选运算方式，再画或生成新蒙版。

2. **相加**保留任一区域。用画笔补回主体漏选部分，同时保留 AI 组件。

![相加 (A ∪ B) · 相减 (A − B) · 交集 (A ∩ B)](./assets/controls.svg)

3. **相减**从当前蒙版扣除重叠处。从线性渐变减去人物可避开人物。交换顺序会改变结果。

4. **交集**只留重叠区。主体与径向渐变相交后，展开组即可单独移动渐变。亮度范围和渐变控制柄仍可编辑。
