---
name: affinity-photo-live-stack-operators
title: "实时堆叠组的对齐与运算模式"
description: "在对齐的序列中剔除短暂出现的对象、平均噪声或提取变化。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["新建堆叠", "实时对齐", "异常值", "中值", "平均值", "范围"]
sources:
  - title: "Affinity Photo 2 · 图像堆栈"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Stacking/stacks.html"
  - title: "Affinity Photo 2 · 使用堆叠删除对象"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Stacking/stacks_objectremoval.html"
  - title: "Affinity Photo 2 · 使用堆叠降噪"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Stacking/stacks_noisereduction.html"
---

# 实时堆叠组的对齐与运算模式

在对齐的序列中剔除短暂出现的对象、平均噪声或提取变化。

1. 选择 **文件 > 新建堆叠 > 添加**。启用 **自动对齐图像**。**缩放** 调整位置与大小，**透视** 还校正视角变化。**实时对齐** 保留各层可编辑的透视滤镜。

2. 在 **图层** 面板单击 **实时堆叠组** 的模式图标。默认 **中值** 可排除短暂异常。移除移动对象时，每个背景位置应在过半帧中无遮挡。

![实时堆叠组的对齐与运算模式 · 中值 · 平均值 · 范围](./assets/controls.svg)

3. **平均值** 对所有样本求平均以降低独立噪声，移动内容可能拖影。**异常值** 强调帧间差异，适用于序列合成。

4. **最大** 保留最亮值，**最小** 保留最暗值。**范围** 显示两者之差。沿高差值轮廓查找错位，调整对应图层的对齐手柄。
