---
name: illustrator-intertwine-rings
title: "交织：局部堆叠顺序与交叠区域选择"
description: "交织可局部改变交点的前后关系，保留连续路径和其他位置的堆叠顺序。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [交织, 交叠区域, 堆叠顺序]
sources:
  - title: "交织对象"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/reshape-transform-objects/create-intertwined-objects.html"
---

# 交织：局部堆叠顺序与交叠区域选择

交织组保存局部堆叠关系。不同交点可由不同对象居前。

1. **建立交织组**　按 **V** 选中交叠对象，执行 `对象 > 交织 > 制作`。`窗口 > 图层` 中会出现**交织**组。
2. **选择交点**　悬停在两个对象的交叠区，单击高亮区域即可交换此处的前后关系。其他交点的顺序保持不变。

![单独指定一处交点 · 两处都是橙环在前 · 只圈住上方交点](./assets/setup.svg)

3. **限定范围**　围绕交点画闭合圈，或按住 **Shift** 拖出矩形。将相邻交点留在选区之外。
4. **排列多条路径**　圈住交叠区，悬停到目标路径高亮后右击。可向前或向后移动一层，也可直接移到最前或最后。
5. **修改交织**　选 `对象 > 交织 > 编辑`，或在**图层**中将其他路径拖入组内。交织不支持嵌套，也不支持实时上色、重复和图形工具生成的图表。**释放**可恢复原始对象。

![沿着环带检查前后关系 · 上方交点由青环压住橙环 · 下方交点由橙环压住青环](./assets/result.svg)
