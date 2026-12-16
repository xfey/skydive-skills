---
name: cloudflare-worker-secrets
title: "Worker 环境变量与机密"
description: "选择可见运行配置或只写机密，并跨版本轮换。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Workers", "环境变量", "机密"]
sources:
  - title: "Cloudflare Docs · Environment variables"
    url: "https://developers.cloudflare.com/workers/configuration/environment-variables/"
  - title: "Cloudflare Docs · Secrets"
    url: "https://developers.cloudflare.com/workers/configuration/secrets/"
---

# Worker 环境变量与机密

**Workers 和 Pages → Worker → 设置 → 变量和机密 → 添加**

选择可见运行配置或只写机密，并跨版本轮换。

- 选择服务目标环境的 Worker。运行时变量与 Git 构建变量分开。变量名要与应用绑定完全一致。

- 可见字符串用文本，结构化配置可选 JSON。文本类型的 `false` 仍是字符串。

- 凭据选“机密”（Secret）。粘贴值并部署。名称仍可见，面板无法再次显示保存的值。

![文本 → 部署 → 值可见 / 机密 → 部署 → 界面仅显示名称](./assets/diagram.svg)

- 轮换时先准备新凭据，再更新机密并部署。确认接收服务接受新凭据后再撤销旧凭据。

- 更换绑定类型时先用新名称，更新引用后再移除旧绑定。预览输出及实时日志都应避免回显机密值。
