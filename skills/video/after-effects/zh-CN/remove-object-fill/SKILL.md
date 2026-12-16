---
name: after-effects-remove-object-fill
title: "内容识别填充：填充方法与参考帧"
description: "建立透明填充区域，限定处理范围，利用参考帧引导视频去物。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["内容识别填充", "视频去物", "参考帧", "空镜"]
sources:
  - title: "使用内容识别填充，移除视频中不需要的对象"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/remove-objects-from-your-videos/content-aware-fill.html"
  - title: "使用 After Effects 蒙版跟踪器"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/track-mask/rigid-mask-tracking.html"
  - title: "星美男 AE 公开课 • 145 内容识别填充"
    url: "https://www.lookae.com/xmn-ae/"
---

# 内容识别填充：填充方法与参考帧

截取一段相邻帧能看到被遮背景的镜头来处理。

1. 用 **B、N** 限定工作区域。在素材上沿目标及移动投影画紧凑蒙版。选蒙版后用 `动画 > 跟踪蒙版`，在 **蒙版路径** 补掉漏框。

2. 将蒙版模式设为 **相减**，隐藏下方完整副本。查看整个工作区域，确保目标处一直透明。

![填充目标、原片、透明缺口、补回背景](./assets/diagram.svg)

3. 打开 `窗口 > 内容识别填充`，选 **范围 > 工作区域**。**填充方法** 中，移动目标用 **对象**，平面细节用 **表面**，纹理少且均匀的背景用 **边缘混合**。

4. 有残边时把 **阿尔法扩展** 增大几像素。曝光变化时试 **光照校正 > 中**。点 **生成填充图层**。

5. 若纹理不匹配，隐藏失败的填充层，在问题帧选回蒙版素材，点 **创建参考帧**。在 Photoshop 修补并原位保存，保持参考帧可见，重新生成。

![待移除物体  /  修复后的纹理](./assets/preview.png)
