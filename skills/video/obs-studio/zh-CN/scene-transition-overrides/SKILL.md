---
name: obs-studio-scene-transition-overrides
title: "场景转场与目标场景覆盖"
description: "设置默认硬切、淡入淡出或亮度擦除，再为指定目标场景覆盖转场。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["转场动画", "覆盖转场动画", "亮度擦除"]
sources:
  - title: "OBS Studio Overview Guide"
    url: "https://obsproject.com/zh-cn/kb/obs-studio-overview"
  - title: "OBS Studio · obs-transitions · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-transitions/data/locale/zh-CN.ini"
---

# 场景转场与目标场景覆盖

`转场动画`停靠窗口指定常用的场景切换方式。覆盖设置归进入的场景所有，因此反向切回时效果可以不同。

1. 打开`停靠窗口 > 转场动画`。`直接切换`立即更换画面，`淡入淡出`交叉混合两幅画面。`时长`决定定时转场用时。

2. 60 fps 下，300 ms 的淡入淡出约跨 18 帧。直接切换没有中间混合帧，时长数值不起作用。

3. 点 + 添加`亮度擦除`。选择`线性水平`等灰度`图像`。亮度决定显现顺序，`反转`调换顺序，`柔和度`加宽混合边缘。

![直接切换、淡入淡出与水平擦除的五个采样时刻](./assets/diagram.svg)

4. 在`场景`右击目标场景选`覆盖转场动画`。在此指定转场与时长。从其他场景进入此场景时均使用这组覆盖值。

5. 将覆盖设回`无`即可继承停靠窗口所选转场。`工作室模式`下用`转场动画`送出已预选的目标场景。
