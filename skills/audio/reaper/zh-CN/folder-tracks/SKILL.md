---
name: reaper-folder-tracks
title: "文件夹边界与父级发送"
description: "按轨道顺序划定子混音，逐级追踪嵌套轨道的输出。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["文件夹轨", "父级发送", "主控"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 100"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=100"
  - title: "REAPER Videos · 10. Folders"
    url: "https://www.reaper.fm/videos.php#GGY4UYBbxyM"
---

# 文件夹边界与父级发送

1. 在子轨上方插入一轨，点文件夹控件直至提示 `Track is folder`。下方轨道会向内缩进一级。

2. 把最后一条子轨的控件切到 `Track is last track in folder`。这条轨道仍送入文件夹，下一轨回到外层。

3. 打开子轨的 `Route` 窗口。启用父级发送后，1/2 通道通常送至直接上级文件夹。顶层轨道则送往主控。

![文件夹层级](./assets/diagram.svg)

4. 在文件夹轨的 `FX` 链加入共用处理。文件夹推子控制汇总输出，该轨自身的媒体也会参与混音。

5. **⌥ 点按**（**Alt 点按**）`Route` 可切换主控或父级通路。子轨若只送另一条总线，关掉此通路可避免重复输出。

6. 点击文件夹折叠按钮改变子轨高度。要改变归属，上下拖动轨道，按插入线的缩进判断层级。
