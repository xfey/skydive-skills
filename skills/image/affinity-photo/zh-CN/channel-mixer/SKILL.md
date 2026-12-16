---
name: affinity-photo-channel-mixer
title: "通道混合器的输出权重与通道交换"
description: "重新分配各输出通道的源分量权重，交换红蓝通道或用颜色控制 Alpha。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["通道混合器", "RGB", "Alpha", "红色输出", "绿色输出", "蓝色输出"]
sources:
  - title: "Affinity Photo 2 · 通道混合器调整"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Adjustments/adjustment_channelMixer.html"
  - title: "Affinity Photo 2 · 应用调整"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Adjustments/adjustment_applying.html"
---

# 通道混合器的输出权重与通道交换

重新分配各输出通道的源分量权重，交换红蓝通道或用颜色控制 Alpha。

1. 选择 **图层 > 新建调整图层 > 通道混合器**。第一个菜单选择颜色模型，可与文档不同。第二个菜单指定一个 **输出通道**。

2. 各滑块表示输入分量对当前输出的权重。在 RGB 中，权重合计 100% 且 **偏移** 为零时，中性输入在此通道的数值保持不变。

![通道混合器的输出权重与通道交换 · 红色输出 · 绿色输出 · 蓝色输出](./assets/controls.svg)

3. 交换红蓝时，红色输出设红 0%、蓝 100%，蓝色输出设红 100%、蓝 0%。绿色输出保持默认，绿色对另两项的贡献均为零。

4. **偏移** 整体抬高或降低当前输出。选择 **Alpha** 作为输出，可把源通道的对比变化转化为透明度变化。
