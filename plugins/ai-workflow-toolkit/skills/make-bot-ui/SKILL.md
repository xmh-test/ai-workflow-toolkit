---
name: make-bot-ui
description: "【平台】为通过 Webhook 唤起 Grok Bot 的页面准备交接与本地设计。真实接入需 Cursor Routines、Grok Bot、密钥交接及服务端。Codex 仅准备方案和模拟验证"
---

**平台 · Grok Bot 页面交接**　真实接入需 Cursor Routines、Grok Bot、密钥交接及服务端。Codex 仅准备方案和模拟验证

# Grok Bot 接入准备

本条标记为平台交接。上游实现依赖 Cursor Routines 的 Webhook、服务端发送密钥与 Grok Bot。当前插件没有注册这些服务，不能用普通工具模拟真实认证、触发或密钥交接。

先区分界面原型与真实接入。原型可在本地使用模拟回执，交付界面操作、请求字段、允许的动作和失败提示。真实接入时只提供经核实的服务端协议和待办。密钥只能通过受信任的密钥管理界面提供，不出现在页面、聊天、日志或源码中。未经明确授权不发起远程触发、不配置隧道、不将端口公开。

将演示和真实结果分开，提供[固定版本的上游流程](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/make-bot-ui/SKILL.md)供持有相应工具和权限的操作者核对。
