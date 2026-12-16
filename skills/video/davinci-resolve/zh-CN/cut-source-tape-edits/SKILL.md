---
name: davinci-resolve-cut-source-tape-edits
title: "快编页源磁带、智能插入与波纹覆盖"
description: "连续浏览整个媒体夹，区分最近切点插入与改变时长的覆盖。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["快编", "源磁带", "智能插入", "波纹覆盖"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 559–564, 566–569"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=559"
---

# 快编页源磁带、智能插入与波纹覆盖

快编页上层时间线显示整个剪辑，下层显示局部细节。智能指示器标出智能插入将采用的切点。

1. 按 **Shift+3**，选择媒体池中的媒体夹，点击检视器的 `源磁带`。虚拟序列按媒体夹排序连续播放，选择下级媒体夹可缩小范围。

2. 用 **J K L** 倒放、停止、正放，以 **I** 和 **O** 标记源区间。焦点切到时间线后按 **Option+X**（Windows **Alt+X**）清除时间线标记。

3. 移到切点附近观察指示器。`智能插入` 从指示的最近切点插入源区间，后续内容右移。

![智能插入推后 B 和 C，波纹覆盖替换 B](./assets/diagram.svg)

4. 在轨道 1 使用 `波纹覆盖` 会替换播放头下的片段，有时间线入出点时仅替换标记范围。总时长变化为 **新长度减被替换长度**。

5. 用 `附加到尾部` 可忽略播放头位置并接到末尾。`叠加编辑` 在上层覆盖指定区间，下层切点保留。
