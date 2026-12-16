---
name: indesign-compound-paths
title: "路径查找器运算与复合路径镂空"
description: "按交叠区域或堆叠顺序合并轮廓，通过路径方向调整镂空。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["路径查找器", "复合路径", "反转路径", "排除重叠"]
sources:
  - title: "创建复合形状"
    url: "https://helpx.adobe.com/cn/indesign/desktop/create-lines-and-shapes/combine-and-convert-paths/create-compound-shapes.html"
  - title: "创建复合路径"
    url: "https://helpx.adobe.com/cn/indesign/desktop/create-lines-and-shapes/combine-and-convert-paths/create-compound-paths.html"
  - title: "填充复合路径中的空白区域"
    url: "https://helpx.adobe.com/cn/indesign/desktop/create-lines-and-shapes/combine-and-convert-paths/fill-empty-spaces-in-compound-paths.html"
  - title: "拆分复合路径"
    url: "https://helpx.adobe.com/cn/indesign/desktop/create-lines-and-shapes/combine-and-convert-paths/break-out-compound-paths.html"
---

# 路径查找器运算与复合路径镂空

路径查找器计算新边界。复合路径让多条子路径共用填充与描边。

1. **交叠**　选择交叠形状，打开 `窗口 > 对象和版面 > 路径查找器`。添加保留并集，相交仅保留共有部分，排除重叠去除两形状的公共区域。

2. **堆叠**　去除用前方形状切掉后方形状的一部分，减去后方则反过来。运算前调整堆叠顺序可交换保留的一侧。

![相交 · 保留公共区域 · 排除重叠 · 仅保留两侧区域](./assets/compound-paths.svg)

3. **复合**　选中嵌套路径，执行 `对象 > 路径 > 创建复合路径`。最底层对象提供填充和描边。一幅置入图像或一个渐变可以跨越多条子路径。

4. **镂空**　内孔被填满时，用直接选择工具（`A`）选内轮廓上的点，再选 `对象 > 路径 > 反转路径`。释放复合路径可拆出子路径，已经减去的边界不会恢复。
