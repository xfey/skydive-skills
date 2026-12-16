---
name: audition-automation-modes
title: "自动化写入模式与关键帧精简"
description: "控制推子何时开始记录，以及松开后继续写入还是返回原包络。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["读取", "写入", "闭锁", "触动", "自动化"]
sources:
  - title: "在 Adobe Audition CC 中使用包络自动混音 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/mixing-multitrack-sessions/automating-mixes-envelopes1.html"
---

# 自动化写入模式与关键帧精简

虚线表示原包络，阴影区表示播放时手动调整控件的时段。

1. 在编辑器或混合器打开**轨道自动化模式**。**关**在播放和混缩时忽略轨道包络，**读取**跟随现有点且不记录操作。

2. **写入**从播放开始就覆盖，即使还没移动推子。需保持不变的参数可在通道中启用**保护参数**。

![写入 · 播放开始即写入 · 闭锁 · 保持至停止 · 触动 · 松开后返回](./assets/diagram.svg)

3. **闭锁**从首次调整开始写入，松开后持续写入最后的值，直到停止播放。

4. **触动**在松开后回到原曲线。在**多轨**首选项中把**自动匹配时间**设为 0 至 5 秒，控制返回速度。

5. **线性编辑点细化**去除重复的静态点，**减少最小时间间隔**控制记录点的间距。回放时切回**读取**。
