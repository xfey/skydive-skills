---
name: reaper-consolidate-tracks
title: "整合轨道并按统一时间起点导出"
description: "把分散剪辑整合到统一起点的音频文件，保留轨道混音处理的调整空间。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["整合导出", "分轨文件", "时间选区"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 414"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=414"
  - title: "REAPER Videos · Consolidate & Export Tracks"
    url: "https://www.reaper.fm/videos.php#KClN0Pl-PWs"
---

# 整合轨道并按统一时间起点导出

1. 选中轨道，按需划出时间选区。打开 `File > Consolidate/Export tracks…`，生成不含轨道效果、推子与声像处理的轨道文件。

2. 选 `Entire project`、`Time selection` 或自定范围。把统一起止时间应用到全部轨道或仅所选轨道。

3. 把 `Ignore silence shorter than` 设得比最长空档更长，使静音保留在连续文件内。阈值过低会将稀疏轨道拆成多个文件。

![统一导出起点](./assets/diagram.svg)

4. 设置通道、采样率与重采样模式。WAV 还需设位深与 BWF 选项。含音符的轨道另行检查 MIDI 处理方式。

5. 指定输出目录。关闭 `Update project with consolidated files` 保留原剪辑布局。若要替换成整合文件，启用该选项并指定新工程名。

6. 点 `Process`。在接收端工作站把连续文件对齐到同一起点。若需要带轨道处理的文件，可用 `File > Render…` 的 `Selected tracks (stems)`。
