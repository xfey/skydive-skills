---
name: logic-pro-smart-controls
title: "智能控制的多参数映射"
description: "把多个插件参数映射到同一旋钮，分别设定范围并学习硬件控制器。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["智能控制", "参数映射", "学习"]
sources:
  - title: "Apple · Logic Pro · 映射屏幕控制"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp076273cd/mac"
  - title: "Apple · Logic Pro · 编辑映射参数"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpc1eebede/mac"
  - title: "Apple · Logic Pro · 将硬件控制分配给屏幕控制"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp0155c51f/mac"
  - title: "Apple · Logic Pro · 全局命令"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp02bf31b6/mac"
---

# 智能控制的多参数映射

参数映射将屏幕控制连接到声音参数，外部分配则将硬件连接到该屏幕控制。

1. 选择轨道，选 `显示 > 显示智能控制`（Logic Pro 11 为 **B**，13 的键盘命令表列为 **Y**），点按检查器按钮。选择要分配的屏幕旋钮或推子。

2. 展开“参数映射”，点按“学习”并移动插件中的目标控制。关闭学习结束分配。

3. 从现有映射弹出式菜单选“添加映射”，选择第二个参数。移动屏幕控制会同时改变两项。

![反向变化的参数范围](./assets/diagram.svg)

4. 分别设置各映射的最小值和最大值，反转其中一项可使两项反向变化。拖动三点控制柄排序，最上方映射决定显示值。

5. 在“外部分配”下开启学习，转动实体旋钮后结束学习。硬件现在会驱动该屏幕控制的全部映射。
