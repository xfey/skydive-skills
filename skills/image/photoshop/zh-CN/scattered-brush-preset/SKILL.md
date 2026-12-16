---
name: photoshop-scattered-brush-preset
title: "自定义画笔预设的笔尖定义、形状动态与散布控制"
description: "从灰度图定义笔尖，控制间距、抖动与散布，将画笔设置导出为 ABR。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [画笔设置, 散布, 形状动态, 笔刷, ABR]
sources:
  - title: "在 Photoshop 中用图像创建画笔笔尖 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/apply-painting-techniques/brushes-presets/create-brush-tip-image.html"
  - title: "Photoshop 画笔动态参考 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/apply-painting-techniques/fill-objects-selections-layers/brush-dynamics-settings.html"
  - title: "在 Photoshop 中创建自定义画笔 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/apply-painting-techniques/brushes-presets/create-brush-set-painting-options.html"
  - title: "CC2018，产品特性之画笔详解 - 设计趣事 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2017/145690.html"
---

# 自定义画笔预设的笔尖定义、形状动态与散布控制

画笔笔尖记录不透明度。黑色完全着色，白色透明，灰色部分着色。实际笔触颜色取自前景色。

1. 选中笔尖图像。需要硬边时设 **羽化 0 像素**。选 `编辑 > 定义画笔预设`。彩色图像在定义笔尖时转为灰度。
2. 选 **画笔工具（B）**，按 **F5** 打开 `窗口 > 画笔设置`。**画笔笔尖形状** 中的 **间距** 按笔尖直径的百分比控制落笔间隔。连续笔触试 **5–15%**，分散印迹试 **85–150%**。
3. 在 **形状动态** 中，**大小抖动** 控制直径随机变化，**最小直径** 限制下限。**角度抖动** 随机旋转笔尖。角度的 **控制** 选 **方向** 可跟随笔画，大小的控制选 **钢笔压力** 可响应压感。

![画笔笔画，单个笔尖，角度与大小，两轴散布](./assets/diagram.svg)

4. **散布** 使印迹横向偏离笔画。勾选 **两轴** 后沿笔画方向也会变化。**数量** 控制每个间隔的印迹数。先试 **散布 180%、数量 2**，堆积过密时降低数量。
5. 在 `窗口 > 画笔` 选 **新建画笔预设**，不包含颜色。选中预设，执行 **导出选中的画笔** 存为 **.abr**。

![画笔设置，画笔笔尖形状，形状动态，散布](./assets/settings.svg)
