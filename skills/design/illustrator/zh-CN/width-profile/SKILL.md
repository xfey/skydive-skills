---
name: illustrator-width-profile
title: "宽度工具：不对称描边与宽度配置文件"
description: "宽度工具可分别编辑路径两侧的描边宽度，并将粗细分布保存为可复用的配置文件。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [宽度工具, 宽度点, 可变宽度, 宽度配置文件]
sources:
  - title: "创建可变宽度笔划"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/create-variable-width-strokes.html"
  - title: "编辑外观属性"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/special-effects-styles/apply-graphic-styles/edit-appearance-attributes.html"
---

# 宽度工具：不对称描边与宽度配置文件

宽度点可独立控制描边而不移动中心线。使用实线描边，多重描边需先在外观面板选定目标行。

1. **放置宽度点**　按 **Shift+W** 选**宽度工具**。悬停到描边上出现空心菱形，向外拖加宽，向内拖收窄。
2. **调整单侧**　按住 **Option**（Windows **Alt**）拖动一侧手柄。双击点打开**宽度点编辑**，解除**边 1** 与**边 2** 的联动后输入数值。总宽等于两侧之和，如 2 + 6 = **8 pt**。

![分别控制路径两边 · 放置宽度点 · 两边分别为 2 pt 和 6 pt](./assets/setup.svg)

3. **调整分布**　沿路径拖动菱形可移动最宽处。按住 **Shift** 单击可多选宽度点。将端点宽度收至接近零即可形成渐尖末端。
4. **保存配置文件**　在 `窗口 > 描边` 打开宽度配置文件列表，点**添加到配置文件**并命名。选中另一条描边，选择已存配置文件即可复用粗细分布。
5. **缩放与移除**　改变**粗细**可整体缩放各点宽度。选**统一**可取消宽度变化。`对象 > 路径 > 轮廓化描边` 将可见描边转成填色轮廓，宽度手柄随之移除。

![保留可调的粗细节奏 · 移动重笔位置 · 把配置文件套到另一条曲线](./assets/result.svg)
