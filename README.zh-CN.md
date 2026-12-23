# 长篇小说防吃书设定库模板（Markdown / Obsidian / Notion 通用）

[![版本](https://img.shields.io/github/v/release/mimonovel/long-form-novel-templates?label=%E7%89%88%E6%9C%AC&color=2563eb)](https://github.com/mimonovel/long-form-novel-templates/releases/latest) [![累计下载](https://img.shields.io/github/downloads/mimonovel/long-form-novel-templates/total?label=%E7%B4%AF%E8%AE%A1%E4%B8%8B%E8%BD%BD&color=087f70)](https://github.com/mimonovel/long-form-novel-templates/releases) [![许可证](https://img.shields.io/github/license/mimonovel/long-form-novel-templates?label=%E8%AE%B8%E5%8F%AF%E8%AF%81&color=6554b3)](./LICENSE)

> 一套专为十万字以上长篇、悬疑群像与强世界观作品设计的「最小可用状态机设定模板」——砍掉无用百科字段，只保留真正影响下一章剧情与防穿帮的核心状态。

[English README](./README.md)

## 下载 v1.0.0

[下载简体中文版 ZIP](https://github.com/mimonovel/long-form-novel-templates/releases/download/v1.0.0/long-form-novel-templates-v1.0.0-zh-CN.zip) · [下载英文版 ZIP](https://github.com/mimonovel/long-form-novel-templates/releases/download/v1.0.0/long-form-novel-templates-v1.0.0-en.zip)

每个压缩包包含 4 份 Markdown 模板、对应语言的使用指南和 CC0 许可全文。解压后即可使用，无需注册。

## 为什么这套模板能用得久？

绝大多数精美的长篇设定集都会在写到第 30 章前后弃坑，原因不是作者懒，而是把设定集写成了“不会跟着正文演进的静态百科”：

- 配角随口说出他此时根本不该知道的秘密（**信息差穿帮**）；
- 第 21 章还在姐姐兜里的钥匙，第 47 章突然被弟弟掏了出来（**道具归属漂移**）；
- 开篇定好的力量代价，打到高潮时被随手豁免（**世界规则崩坏**）。

这套模板把每章收工后的设定同步压缩到 3~5 分钟，只记录**不可逆状态变更**。

## 模板清单

| 中文模板 | English | 用途 |
| :--- | :--- | :--- |
| [人物知情表](./templates/01-character-knowledge-ledger.zh-CN.md) | [Character knowledge ledger](./templates/01-character-knowledge-ledger.md) | 区分人物已确认的事实、推测和尚未得知的秘密，标出原文出处。 |
| [物品与伏笔追踪表](./templates/02-items-and-foreshadowing-tracker.zh-CN.md) | [Items and foreshadowing tracker](./templates/02-items-and-foreshadowing-tracker.md) | 记录道具去向和损耗，区分读者与角色所知，标记伏笔最早揭晓时点。 |
| [世界观规则五格表](./templates/03-worldbuilding-five-grid-rules.zh-CN.md) | [Worldbuilding rules](./templates/03-worldbuilding-five-grid-rules.md) | 写清规则的生效范围、可见结果、代价和例外。 |
| [章末五分钟检查清单](./templates/04-chapter-settlement-checklist.zh-CN.md) | [Five-minute chapter checklist](./templates/04-chapter-settlement-checklist.md) | 记录本章变化，完成五项检查，给下一章留一个开场动作。 |

## 使用方法

1. 从上表选择中文版（`.zh-CN.md`），复制到 **Obsidian** 或本地书稿目录，也可以导入 **Notion**。把示例行替换成自己的故事；
2. 不要一口气填完全书设定——只填接下来 3 章会出场的人物、物品与规则；
3. 每写完一章，只更新本章真正发生不可逆变化的那几行。

## 免登录在线工具与自动同步方案

- 想在浏览器里直接填表导出 Markdown？可使用免费纯本地工具：[小说人物信息差与伏笔追踪表生成器](https://mimo.work/tools/novel-bible-generator)；
- 想免费本地扫描草稿里的信息差越界与道具冲突？可使用：[小说防穿帮在线快速体检（0 积分试玩版）](https://mimo.work/tools/consistency-checker)；
- 如果你不想每写完一章都手工维护这些表格，可以了解 **[米默小说（MimoNovel）](https://mimo.work/)** —— 面向长篇作者的状态机创作工作台，在章节定稿时自动提炼带正文原句引证的人物、物品、伏笔变化，由作者勾选后自动同步给下一章。

## 许可协议

本模板库采用 [CC0 1.0 通用](./LICENSE)。你可以复制、修改模板，用于个人或商业小说创作。
