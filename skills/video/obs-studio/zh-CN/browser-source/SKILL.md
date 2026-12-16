---
name: obs-studio-browser-source
title: "浏览器源的视口、生命周期与音频"
description: "独立设置网页视口与场景缩放，控制重载、交互和混音器音频。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["浏览器", "自定义 CSS", "通过OBS控制音频", "交互"]
sources:
  - title: "Browser Source"
    url: "https://obsproject.com/zh-cn/kb/browser-source"
  - title: "OBS Studio · obs-browser · zh-CN"
    url: "https://github.com/obsproject/obs-browser/blob/master/data/locale/zh-CN.ini"
---

# 浏览器源的视口、生命周期与音频

浏览器先把网页视口渲染为源纹理。修改视口尺寸可能引起网页重排，场景项变换只缩放已渲染的像素。

1. 在`源`点 + 选`浏览器`。输入`URL`或勾选`本地文件`。按网页布局用 CSS 像素设置`宽度`和`高度`。

2. 在`自定义 CSS`中可填 `body { margin: 0; background: transparent; }`。不透明的子元素仍会遮挡下层。

3. `当不可见时关闭源`会卸载隐藏页面，丢失内存状态。`当场景变为活动状态时，刷新浏览器`会在激活时重新加载。要延续页面状态可同时关闭两项。

![网址和 CSS 决定网页视口内容，交互和音频分别控制](./assets/diagram.svg)

4. 右击源选`交互`，向网页发送点击、滚动和键盘输入。在预览中拖动则移动场景项。

5. 勾选`通过OBS控制音频`后可在混音器中单独加滤镜和分配音轨。用`使用自定义帧率`单独指定网页渲染频率。
