---
name: cloudflare-rules-simulator
title: "规则模拟器与请求评估"
description: "复现请求匹配条件，按顺序查看评估步骤。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Rules simulator", "Trace", "请求标头"]
sources:
  - title: "Cloudflare Docs · Use Rules simulator"
    url: "https://developers.cloudflare.com/rules/simulator/how-to/"
  - title: "Cloudflare Docs · Phases list"
    url: "https://developers.cloudflare.com/ruleset-engine/reference/phases-list/"
---

# 规则模拟器与请求评估

**帐户 → 规则 → 模拟器（Rules simulator）**

复现请求匹配条件，按顺序查看评估步骤。

- 在规则模拟器（原 Trace）输入本帐户主机的完整 URL。保留准确的协议、路径、查询字符串及末尾斜杠。

- 选择 HTTP 方法。POST、PUT 或 PATCH 可填写代表性的请求正文。敏感字段用模拟值。

- 若筛选依赖用户代理和请求标头、Cookie 或地理位置，填写对应属性。两次模拟间只变更一个属性以定位具体条件。

![请求 URL → 方法与标头 → 运行模拟 → 阶段顺序 → 所有配置 → 命中或未命中](./assets/diagram.svg)

- 选择运行模拟。按显示顺序定位终止请求的重定向、阻止或质询。遇到重定向时，用目标 URL 再模拟一次请求。

- 在显示结果中选所有配置，查看已评估但未命中的条件。停用规则不参与评估。复制配置 JSON 可在修改后复用相同输入。
