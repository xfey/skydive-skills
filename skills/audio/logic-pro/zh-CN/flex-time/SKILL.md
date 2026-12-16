---
name: logic-pro-flex-time
title: "Flex Time 算法与伸缩锚点"
description: "选择时间伸展方式，用一个或三个 Flex 标记控制时序修正范围。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["Flex Time", "切片", "节奏", "复音"]
sources:
  - title: "Apple · Logic Pro · Flex Time 算法和参数"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpa77a4a3f/mac"
  - title: "Apple · Logic Pro · 使用 Flex 标记伸展时间"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpdca9f4c5/mac"
  - title: "Apple · Logic Pro · 主窗口轨道"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpb99be9c5/mac"
---

# Flex Time 算法与伸缩锚点

瞬变标记表示检测到的起音，Flex 标记则固定位置并限定伸展范围。

1. 在轨道区域选 `编辑 > 显示 Flex Pitch/Time`（11 为 **⌘F**，13 的键盘命令表列为 **F**），启用轨道 Flex，打开 Flex 模式菜单。“自动”分析素材并选择算法。

2. “切片”按起音移动切片，保留片内时长。用“填充间隙”处理击打间的空隙。“节奏”通过循环切片间的素材延续声音。

3. 单音旋律选“单音”，和弦或完整混音选“复音”。“速度”联动速度与音高，Tempophone 产生颗粒效果。

![单标记与三标记编辑](./assets/diagram.svg)

4. 点按波形上半部加一个标记。点按下半部加三个标记，同时固定前后两个瞬变。

5. 向右拖移中间标记，左侧伸长、右侧缩短。垂直拖到另一轨道可吸附到高亮的瞬变。
