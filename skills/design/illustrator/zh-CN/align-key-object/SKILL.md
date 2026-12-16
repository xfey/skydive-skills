---
name: illustrator-align-key-object
title: "对齐面板：关键对象与精确分布间距"
description: "对齐面板可固定关键对象，并按边缘间隙或中心距离分布其他对象。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [对齐, 关键对象, 分布间距, 画板]
sources:
  - title: "对齐或分布所选对象"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/arrange-objects/align-and-distribute-objects.html"
  - title: "按特定距离分布对象"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/arrange-objects/distribute-objects-by-specific-distances.html"
---

# 对齐面板：关键对象与精确分布间距

先指定对齐基准，再选对齐方式。对象宽度不同时，中心等距时边缘间隙可能不同。

1. **选择基准**　用**选择工具**（**V**）按住 **Shift** 单击多个对象。按 **Shift+F7** 打开 `窗口 > 对齐`。**对齐所选对象**使用选区的整体边界，**对齐画板**使用活动画板。
2. **固定一个对象**　松开 **Shift**，再次单击已选中的某个对象。粗轮廓标出关键对象，面板自动切换到**对齐关键对象**。点**垂直居中对齐**，其他对象将对齐到它的水平中心线，关键对象保持原位。

![对齐关键对象 · 松开 Shift 后再次单击 · 垂直居中对齐](./assets/setup.svg)

3. **选择等距方式**　**水平居中分布**使中心距离相等。相邻对象宽度为 A、B，中心距离为 p 时，边缘间隙为 **p − (A + B) ÷ 2**。需要间隙相等时用**分布间距**。
4. **指定间隙**　保持关键对象选中，在面板菜单选**显示选项**。在**分布间距**输入数值，点**水平分布间距**或**垂直分布间距**。输入零可让相邻对象的边界相接。
5. **计算总宽**　N 个对象排成一行时，总宽等于各对象宽度之和加 **(N − 1) × 间隙**。分布命令只调整一次位置。改变组件尺寸后，需再次执行命令恢复间距。

![中心等距与间隙等距 · 中心等距，间隙不同 · 水平分布间距](./assets/result.svg)
