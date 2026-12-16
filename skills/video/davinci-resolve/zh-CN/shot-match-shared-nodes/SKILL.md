---
name: davinci-resolve-shot-match-shared-nodes
title: "RGB 分量图匹配、画廊划像与共享节点"
description: "对照静帧逐片段校正，并用共享节点联动对比度调整。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [镜头匹配, 分量图, 静帧, 共享节点]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 调色师指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · Using Shared Nodes · pp. 3297–3299"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "Cullen Kelly · Shot balance"
    url: "https://www.youtube.com/watch?v=zudyhWzuwVE"
---

# RGB 分量图匹配、画廊划像与共享节点

在两幅图像中比较相同的中性色区域。画廊静帧固定参考画面，**共享节点** 将修改同步到所有关联实例。

1. 按 **Shift+6** 到 `调色` 页，选中已平衡的镜头，右键点击检视器，选 `抓取静帧`。选目标片段，双击 `画廊` 中的静帧，把划像线拖到参照物附近。按 **Option+W**（Windows **Alt+W**）交换两侧。
2. 打开 `示波器 > 分量图`，选 RGB。用 `一级-校色条` 的 `暗部` 对齐暗处细节，`亮部` 匹配中性亮部，最后用 `中灰` 匹配中间调。比较同一物体在三个通道中的相对高度。

![调整前目标片段的中性亮部蓝通道偏高](./assets/parade.svg)

3. 关闭 `划像`。回参考镜头按 **Option+S**（Windows **Alt+S**）加串行节点，标记为 **场景**，调好对比度，右键选 `另存为共享节点`。
4. 在目标片段的节点区空白处右键选 `添加节点 > 场景`，把它串入平衡节点后的绿色连线。取消 `锁定节点` 后调整两镜头共用的参数，再锁回去。
5. 单片段偏差在场景节点之前用本地节点修正。需要彻底脱离联动时，右键将这一个实例转换为校正器节点。

![两个独立的平衡节点共用同一风格](./assets/link.svg)
