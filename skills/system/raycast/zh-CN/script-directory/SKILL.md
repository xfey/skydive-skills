---
name: raycast-script-directory
title: "注册脚本命令并声明输入参数"
description: "让本机脚本出现在主搜索中，设置标题和最多三个有类型的参数。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Create Script Command", "Add Script Directory", "@raycast.argument1", "系统与扩展"]
sources:
  - title: "Script Commands · Raycast Manual"
    url: "https://manual.raycast.com/script-commands"
  - title: "Script Commands · Raycast"
    url: "https://github.com/raycast/script-commands"
  - title: "Arguments · Raycast"
    url: "https://github.com/raycast/script-commands/blob/master/documentation/ARGUMENTS.md"
---

# 注册脚本命令并声明输入参数

让本机脚本出现在主搜索中，设置标题和最多三个有类型的参数。

1. 在 **Settings → Script Commands → Add Script Directory** 选择脚本目录。也可运行 **Create Script Command** 生成相应语言的模板。

2. Bash 脚本首行保留 `#!/bin/bash`。头部逐行写入 `# @raycast.schemaVersion 1`、`# @raycast.title Show Label` 和 `# @raycast.mode compact`。

3. 另起一行写 `# @raycast.argument1 {"type":"text","placeholder":"Label"}`。Bash 正文用 `echo "$1"` 即可输出输入的标签。

![@raycast.title → 搜索名为 Show Label · @raycast.argument1 → 标签输入框 · "$1" → Bash 首个参数](./assets/diagram.svg)

4. 后续字段依次用 `@raycast.argument2`、`@raycast.argument3`。`password` 遮盖输入，`dropdown` 需要包含 `title` 和 `value` 的 `data` 数组。

5. 在字段的 JSON 对象内加入 `"optional":true` 允许留空，否则需填写才能执行。相对路径默认以脚本目录为基准。

6. 保存到已注册目录。Raycast 会自动检测头部变更。搜索 `Show Label`，填写参数后按 `↩` 运行更新后的命令。
