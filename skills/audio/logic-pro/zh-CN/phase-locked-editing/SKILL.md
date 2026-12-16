---
name: logic-pro-phase-locked-editing
title: "多话筒录音的相位锁定量化"
description: "选定量化时序参考，在 Flex 编辑中同步移动多个话筒轨道。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["量化已锁定", "Q-引用", "相位锁定", "Flex Time"]
sources:
  - title: "Apple · Logic Pro · 量化已激活 Flex Time 的轨道"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp7e16b361/mac"
  - title: "Apple · Logic Pro · “组设置”窗口"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp8e9b8705/mac"
  - title: "Why Logic Pro Rules · Editing multiple tracks with groups"
    url: "https://whylogicprorules.com/groups/"
---

# 多话筒录音的相位锁定量化

同一击打到达不同话筒的时刻略有差别。联动编辑能保留这些微小时间差。

1. 选择片段边界一致的关联轨道。选 `混音 > 创建组`（**⌃⌘G**），打开“组设置”。

2. 勾选“编辑（所选内容）”以联动选择和合成编辑。再勾选“量化已锁定（音频）”来锁定量化时的相位关系。

3. 点按轨道区域的“显示/隐藏 Flex”，为组内各轨道启用相同的 Flex Time 模式。瞬变清晰的鼓录音可选切片。

![多个话筒共用一次时序移动](./assets/diagram.svg)

4. 仅在脚鼓、小军鼓等起音清晰的近话筒轨道启用“Q-引用”。远话筒保留在组内并关闭 Q-引用。

5. 在组内任一片段检查器中选“量化”。引用轨道为全组提供位置。降低“Q-强度”可让全组只向网格靠近一部分。
