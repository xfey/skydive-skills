---
name: after-effects-mocha-screen-replacement
title: "用 Mocha AE 做透视换屏"
description: "跟踪屏幕边框，把平面四角对准显示区域，再将边角定位数据导出到替换画面预合成。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: [Mocha AE, 平面跟踪, 手机换屏, 边角定位, 透视]
sources:
  - title: "After Effects 中的跟踪和稳定运动工作流程"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/track-motion/tracking-stabilizing-motion-cs5.html"
  - title: "Boris FX • Mocha 2025 User Guide"
    url: "https://borisfx.com/documentation/mocha/12.0.0/"
  - title: "School of Motion • Using Mocha for Tracking and Clean Up in After Effects"
    url: "https://schoolofmotion.com/blog/mocha-tracking-clean-up-after-effects"
---

# 用 Mocha AE 做透视换屏

让原片以 100% 缩放铺满合成。上方放一个名为 **新屏幕** 的预合成，尺寸、起始时间、时长与原片一致。让替换画面在预合成内部铺满整帧。

1. 选原片，执行 `效果 > Boris FX Mocha > Mocha AE`。在 **效果控件** 中点 **Mocha** 徽标，定位到屏幕四角都清楚的一帧。
2. 用 **Create X-Spline Layer** 沿有纹理的硬质边框勾选跟踪区，右击闭合。避开不断变化的屏内画面。斜拍镜头除位移、缩放、旋转外，再启用 **Shear** 和 **Perspective**。
3. 向前跟踪，回起始帧再向后跟踪。打开 **Show Planar Surface**，将蓝框四角拖到显示区内沿的四角。打开 **Show Planar Grid** 检查网格有无滑动，保存并关闭 Mocha。

![样条圈住边框纹理，蓝色平面四角对准屏幕内沿](./assets/surface.svg)

4. 在 **跟踪数据（Tracking Data）** 下点 **创建跟踪数据（Create Track Data）**。若弹出列表，选边框层。将 **Export Option** 设为 **Corner Pin（边角定位）**，**Layer Export To** 选 **新屏幕**，点 **Apply Export**。
5. 保留新屏幕外层的默认变换，在预合成内部调整画面大小。若手指划过玻璃，在新屏幕上方放一份原片副本，用蒙版只保留遮挡屏幕的手指。

![四角数据驱动新屏幕，手指在上，原片在下](./assets/export.svg)
