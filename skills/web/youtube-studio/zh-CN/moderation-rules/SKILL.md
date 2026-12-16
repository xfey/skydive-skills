---
name: yt-studio-moderation-rules
title: "评论审核级别、屏蔽字词与用户列表"
description: "配置频道默认审核规则，区分可审核留言与隐藏用户的发言。"
app: youtube-studio
app_name: "YouTube Studio"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["屏蔽的字词", "隐藏的用户", "屏蔽链接", "已获批准的用户"]
sources:
  - title: "YouTube 帮助 · 评论设置"
    url: "https://support.google.com/youtube/answer/4409780?hl=zh-Hans"
  - title: "YouTube 帮助 · 更改评论设置"
    url: "https://support.google.com/youtube/answer/9482556?hl=zh-Hans"
  - title: "YouTube 帮助 · 评论审核"
    url: "https://support.google.com/youtube/answer/9483359?hl=zh-Hans"
---

# 评论审核级别、屏蔽字词与用户列表

**设置 → 社区管理 → 内容控件**

- 在视频评论下选**开启**，选择不审核、基本、严格或全部暂缓。基本模式暂扣疑似不当评论，严格模式范围更广，全部暂缓则逐条审批。

- 默认值用于新上传内容。已有视频可用**内容 → 勾选视频 → 修改 → 评论**。暂停会保留旧评论可见，关闭则隐藏旧评论，重新开启后恢复。

- 在**屏蔽的字词**中用逗号分隔词组，并启用屏蔽链接。命中词组或网址的评论可在**社区 → 评论 → 待审核**保留最多 60 天，匹配的聊天消息会被拦截。

![基本或严格 → 暂扣疑似违规内容。屏蔽的字词 → 审核匹配评论。隐藏的用户 → 不进审核队列](./assets/diagram.svg)

- 进入**用户管理**，将对应频道加入**已获批准的用户**可豁免相应过滤规则。该操作不授予工作室编辑权限。

- 把频道网址加入**隐藏的用户**，或从评论菜单隐藏该用户。其评论将在整个频道隐藏，工作室审核列表也看不到。点击**保存**。

- 字词、链接和隐藏用户规则对整个频道生效。若只需修改单条视频，请用**展开 → 评论和评分**。面向儿童的视频禁用评论。
