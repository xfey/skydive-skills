---
name: pixelmator-pro-sharpen-frequency
title: "锐化、亮度锐化与频率分离"
description: "控制边缘对比的宽度和强度，或分开调整细纹与大范围明暗。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["锐化", "反锐化蒙版", "高通", "频率分离"]
sources:
  - title: "Mac 版 Pixelmator Pro 中的锐化效果"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix6g0vn51xp/mac"
  - title: "Mac 版 Pixelmator Pro 中的其他效果"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix5p2wyz83g/mac"
  - title: "在 Mac 版 Pixelmator Pro 中锐化图像"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix5b2ce3c61/mac"
  - title: "在 Mac 版 Pixelmator Pro 中调整曝光、亮度和对比度"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix1033797c9/mac"
---

# 锐化、亮度锐化与频率分离

1. 按 `F`，选“添加效果 > 锐化 > 锐化”。采用反锐化蒙版思路时调节半径与强度。要保护平坦区域，可给效果图层加蒙版来限制处理范围。

2. “半径”设定边缘附近的作用区域，大半径会加宽对比带。“强度”控制亮边和暗边的反差。

3. 按 `⌘1` 查看，若出现宽光晕则减小半径。调整尺寸后，可在“颜色调整 > 锐化”中从 0.5 至 2 像素半径、10% 至 30% 强度开始轻微增强。

![低通平滑 / 高通细节 / 增强边缘](./assets/diagram.svg)

4. 选择“锐化亮度”可保留颜色饱和度，其强度滑块称为“锐度”。较大范围的局部对比可用“颜色调整 > 基本 > 清晰度”。

5. 在“添加效果 > 其他”中，高通使平坦区域变为中灰并保留边缘。将效果混合模式设为“叠层”以叠回细节。低通则平滑细节。

6. 频率分离在一项效果中提供两个滑块。提高低通加强平滑，提高高通突出边缘。降低效果不透明度可混回原图。
