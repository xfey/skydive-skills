---
name: ableton-live-follow-actions
title: "Clip 和场景的跟随动作"
description: "划定分组，按循环次数或经过的时间触发跳转，分配两种动作的几率。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["跟随动作", "场景", "几率"]
sources:
  - title: "Ableton · Live 12 · 触发 Clip"
    url: "https://www.ableton.com/zh-cn/live-manual/12/launching-clips/#follow-actions"
---

# Clip 和场景的跟随动作

Session 同轨连续排列的 Clip 构成一组。空插槽划分组界，决定相对跳转的范围。

1. 打开触发参数或场景视窗，按 **Shift+Enter** 启用跟随动作。触发按钮出现条纹表示已设置动作。

2. Clip 的 `Linked` 按 Clip 长度或循环次数计时，`Unlinked` 按小节、节拍、十六分音符计时。场景按播放时长计时。

3. 选择动作 A 和 B。中间滑块将 **100%** 分配给两者。几率为零的动作不会触发。

![播放后的跳转条件](./assets/diagram.svg)

4. 向下跳转到组尾后会回到开头。`Any` 可重复当前 Clip，另一种随机模式在有其他选项时排除当前 Clip。`Jump` 按编号跳转。

5. 指定 Clip 量化间隔可能推迟跳转。用【返回 Arrangement】旁的全局启用跟随动作按钮暂停跳转，保留每个动作的设置。
