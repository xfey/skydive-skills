---
name: obs-studio-docks-browser-panels
title: "停靠窗口布局与自定义网页面板"
description: "组合标签页、浮动和还原面板，将操作网页放在画布之外。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["停靠窗口", "自定义浏览器停靠窗口", "锁定停靠窗口"]
sources:
  - title: "OBS Studio Overview Guide"
    url: "https://obsproject.com/zh-cn/kb/obs-studio-overview"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
---

# 停靠窗口布局与自定义网页面板

停靠窗口属于操作界面。网页面板即使获得键盘焦点，也不会自动合成到画面中。

1. 取消勾选`停靠窗口 > 锁定停靠窗口`。拖动标题栏到边缘可分栏，拖到另一面板中央可合并成标签页，拖出主窗口即可浮动。

2. 带浏览器组件的版本可打开`停靠窗口 > 自定义浏览器停靠窗口...`。在同一行填写`停靠窗口名称`和网址，点`应用`。

3. 从`停靠窗口`切换同名面板。关闭标签页只会隐藏面板，删除`自定义浏览器停靠窗口`中的对应行才会移除记录。

![网页停靠在预览右侧，四个面板位于下方](./assets/diagram.svg)

4. 要把网页合成到节目中，在`源`里添加浏览器。采集 OBS 所在的整个显示器也可能把操作面板一并录入。

5. 拔掉显示器后若面板留在屏幕外，用`停靠窗口 > 重置停靠窗口`找回，重新排好后再开启`锁定停靠窗口`。
