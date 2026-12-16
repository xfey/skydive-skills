---
name: illustrator-intertwine-rings
title: "用交织制作双环穿插标志"
description: "只在一个交点交换前后关系，保留两条完整环形路径，方便调整穿插效果。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [交织, 标志, 穿插, 堆叠顺序]
sources:
  - title: "交织对象"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/reshape-transform-objects/create-intertwined-objects.html"
---

# 用交织制作双环穿插标志

链环成立的关键是上、下两个交点的遮挡方向相反。

1. 把两个无填色、描边 **16 pt** 的异色圆相叠，留出两个分开的交叉区。用**选择工具（V）**选中双环。
2. 选 `对象 > 交织 > 制作`。指向上方交点，等该处单独高亮后单击。

![单独指定一处交点，两处都是橙环在前，只圈住上方交点](./assets/setup.svg)

3. 附近有别的笔画时，可改为沿上方交点画闭合圈。按住 **Shift** 拖动可以框选矩形区域。
4. 选中交织组，用 `对象 > 交织 > 编辑` 调整其他交点。三条带交叠时先圈住交点，再右击高亮的路径指定前后顺序。
5. 要加新环，在 `窗口 > 图层` 将路径拖进现有的**交织**组。交织组不能嵌套。用 `对象 > 交织 > 释放` 恢复整体堆叠。

![沿着环带检查前后关系，上方交点由青环压住橙环，下方交点由橙环压住青环](./assets/result.svg)
