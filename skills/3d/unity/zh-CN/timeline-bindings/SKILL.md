---
name: unity-timeline-bindings
title: "Timeline 绑定、激活轨道与控制轨道"
description: "区分可复用的轨道时序和场景绑定，分别控制激活区间与嵌套播放。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["镜头序列", "Timeline", "Playable Director", "Activation Track", "Control Track"]
sources:
  - title: "Timeline 1.8 · Create a Timeline asset and Timeline instance"
    url: "https://docs.unity3d.com/Packages/com.unity.timeline@1.8/manual/wf-create-instance.html"
  - title: "Timeline 1.8 · Activation track properties"
    url: "https://docs.unity3d.com/Packages/com.unity.timeline@1.8/manual/insp-trk-act.html"
  - title: "Timeline 1.8 · Control clip properties"
    url: "https://docs.unity3d.com/Packages/com.unity.timeline@1.8/manual/insp-clip-control.html"
---

# Timeline 绑定、激活轨道与控制轨道

**Window → Sequencing → Timeline**

区分可复用的轨道时序和场景绑定，分别控制激活区间与嵌套播放。

- 选场景游戏对象并点 **Create**。保存 Timeline 资源时生成 Playable Director，将此实例与资源关联。

- 用 **+ → Animation Track**，把 Animator 拖到轨道头，兼容剪辑拖到轨道内。锁定 Timeline 可持续查看当前 Playable Director。

- 剪辑时序属于共享资源，轨道绑定保存在各 **Playable Director**。复用资源时重新指定缺失的场景引用。

![Animation 绑定动画器 · Activation 激活区间 · Control 嵌套播放](./assets/controls.svg)

- 将 **Activation Track** 绑定到游戏对象。剪辑区间激活，空隙停用。轨道 **Post-playback state → Revert** 在停止时恢复初始状态。

- 将另一个 Playable Director 或粒子系统对象拖入 **Control Track** 生成控制剪辑，查看 **Source Game Object** 与受控组件选项。

- 裁切控制剪辑限制嵌套播放。宿主 Playable Director 应位于自身控制的分支之外，避免递归播放或被停用。
