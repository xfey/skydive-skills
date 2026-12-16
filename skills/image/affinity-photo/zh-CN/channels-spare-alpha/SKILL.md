---
name: affinity-photo-channels-spare-alpha
title: "合成通道、备用通道与 Alpha"
description: "存储灰阶覆盖信息，与像素选取项组合后转为可编辑蒙版。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["Alpha", "像素选取项", "通道", "备用通道", "新建蒙版图层"]
sources:
  - title: "Affinity Photo 2 · 使用通道"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Channels/usingChannels.html"
  - title: "Affinity Photo 2 · 编辑通道"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Channels/channelsSelectingEditing.html"
  - title: "Affinity Photo 2 · 备用通道"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Channels/spareChannels.html"
  - title: "Affinity Photo 2 · 从通道创建蒙版"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Channels/maskingChannels.html"
---

# 合成通道、备用通道与 Alpha

存储灰阶覆盖信息，与像素选取项组合后转为可编辑蒙版。

1. 在 **窗口 > 通道** 中，上方合成通道对应整份文档，下方通道随所选图层改变。**可见** 控制显示，**可编辑** 控制哪些通道接收编辑。

2. 右键单击对比明显的通道或 **像素选取项**，选择 **创建备用通道** 并重命名。之后修改源通道不会改变这份副本。

![合成通道、备用通道与 Alpha · 通道 · 备用通道 · 新建蒙版图层](./assets/controls.svg)

3. 右键单击备用通道并选 **加载到像素选取项**。越亮的区域选中程度越高。用 **从像素选取项扣减** 可从已有选区中减去该范围。

4. 选中目标后执行 **图层 > 新建蒙版图层**。在通道面板右键单击蒙版 Alpha 可 **反转** 覆盖。右键单击所选图层的 Alpha 行，填充通道可恢复完全不透明，清除则使其透明。
