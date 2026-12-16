---
name: lightroom-classic-distraction-removal
title: "去除瑕疵中的倒影、人物、灰尘与皮肤瑕疵"
description: "去除瑕疵按玻璃倒影、背景人物和斑点类型提供不同的检测与细化控件。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["去除瑕疵", "倒影", "人物", "灰尘", "瑕疵"]
sources:
  - title: "Remove extra people in a photo"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/distraction-removal-people.html"
  - title: "移除照片中的倒影"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/distraction-removal-reflections.html"
  - title: "移除照片中的传感器灰尘斑点"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/distraction-removal-dust.html"
  - title: "去除照片中的皮肤瑕疵"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/remove-skin-blemishes-from-photos.html"
---

# 去除瑕疵中的倒影、人物、灰尘与皮肤瑕疵

按 **Q** 打开**修改照片 > 移除**，在**去除瑕疵**展开相应分区。各分区单独控制识别结果。

1. **倒影**分离隔玻璃拍摄的两层画面。比较 **0** 原图、**+100** 去倒影与 **−100** 仅倒影。两层识别颠倒时改用另一端。
2. **人物**为检测到的干扰人物显示图钉。按 **Option**（Windows **Alt**）点掉要保留者的图钉，再点**移除**比较生成结果。

![−100 · 倒影 · 0 · 原图 · +100 · 透过玻璃](./assets/controls.svg)

3. 展开**灰尘**，调**大小**并点选遗漏斑点。跨照片重新检测时，在复制设置中只勾**移除 > 灰尘**。
4. 在**瑕疵**中点**应用**，选单张脸或所有人物。**瑕疵**针对临时斑点，**天然痕迹**控制雀斑和痣。用**细化**恢复个别细节。
