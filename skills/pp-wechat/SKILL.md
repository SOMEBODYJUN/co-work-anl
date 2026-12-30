---
name: pp-wechat
description: "通过本人主动导出或官方授权入口整理信息与拟稿。"
---

# 微信

微信官方插件面向特定宿主，先查兼容性。禁止读取聊天数据库、抓取密钥、解密或绕过授权。

## 入口

- 微信官方客户端
- 只处理主动导出或官方授权的内容，发送前预览确认。

## 可单独选择的动作

### 整理选段 · `digest`

只据我主动提供的选段或授权链接，保留发言时间、上下文和行动项，隐藏他人身份。不可见的短视频标为未读取。

### 准备回复 · `reply`

针对指定对象及语境起草回复，核对人名、时间与附件。只有通过官方入口并取得明确授权才可发送。

## 本机操作

本机工作流为 `workflows/wechat-digest.json`，可用只读 MCP 的 `workflow_template` 按 `wechat-digest` 查看。按实际运行结果记录证据。

只接收已获准的单个文件。需要本地留档时用 `python scripts/inbox.py <文件> --kind wechat --dest <私有收件目录>`，对同一内容复用记录，保留人工修改。

## 验收

- 用非敏感样本验证导入，不提取本机密钥或读取聊天数据库。

## 上游依据

- [weixin](https://github.com/Tencent/openclaw-weixin/tree/2560efe620427de3c3ceb4a6a4487fe0bab58ea0)
