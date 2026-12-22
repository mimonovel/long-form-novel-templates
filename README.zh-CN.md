# 长篇小说防吃书设定库模板（Markdown / Obsidian / Notion 通用）

> 一套专为十万字以上长篇、悬疑群像与强世界观作品设计的「最小可用状态机设定模板」——砍掉无用百科字段，只保留真正影响下一章剧情与防穿帮的核心状态。

[English README](./README.md)

## 为什么这套模板能用得久？

绝大多数精美的长篇设定集都会在写到第 30 章前后弃坑，原因不是作者懒，而是把设定集写成了“不会跟着正文演进的静态百科”：

- 配角随口说出他此时根本不该知道的秘密（**信息差穿帮**）；
- 第 21 章还在姐姐兜里的钥匙，第 47 章突然被弟弟掏了出来（**道具归属漂移**）；
- 开篇定好的力量代价，打到高潮时被随手豁免（**世界规则崩坏**）。

这套模板把每章收工后的设定同步压缩到 3~5 分钟，只记录**不可逆状态变更**。

## 模板清单

| 文件 | 用途 | 适用题材 |
| :--- | :--- | :--- |
| [`templates/01-character-knowledge-ledger.md`](./templates/01-character-knowledge-ledger.md) | 人物「已确认事实 / 推测 / 尚不知情红线」独立建账 | 悬疑、群像、多视角、权谋、暗恋感情线 |
| [`templates/02-items-and-foreshadowing-tracker.md`](./templates/02-items-and-foreshadowing-tracker.md) | 关键物品归属与损毁状态 + 伏笔最早揭示章号追踪 | 长篇连载、推理伏笔流 |
| [`templates/03-worldbuilding-five-grid-rules.md`](./templates/03-worldbuilding-five-grid-rules.md) | 用「生效范围 / 可见结果 / 代价 / 例外」五格写活世界观 | 西幻、玄幻、科幻、规则怪谈 |
| [`templates/04-chapter-settlement-checklist.md`](./templates/04-chapter-settlement-checklist.md) | 每章收工 5 分钟定稿增量与更新前三检清单 | 日更网文、断更重启旧稿 |

## 使用方法

1. 直接克隆或下载 `templates/` 目录，放入你的 **Obsidian 仓库**、**Notion 页面** 或本地书稿文件夹；
2. 不要一口气填完全书设定——只填接下来 3 章会出场的人物、物品与规则；
3. 每写完一章，只更新本章真正发生不可逆变化的那几行。

## 免登录在线工具与自动同步方案

- 想在浏览器里直接填表导出 Markdown？可使用免费纯本地工具：[小说人物信息差与伏笔追踪表生成器](https://mimo.work/tools/novel-bible-generator)；
- 想免费本地扫描草稿里的信息差越界与道具冲突？可使用：[小说防穿帮在线快速体检（0 积分试玩版）](https://mimo.work/tools/consistency-checker)；
- 如果你不想每写完一章都手工维护这些表格，可以了解 **[米默小说（MimoNovel）](https://mimo.work/)** —— 面向长篇作者的状态机创作工作台，在章节定稿时自动提炼带正文原句引证的人物、物品、伏笔变化，由作者勾选后自动同步给下一章。

## 许可协议

本模板库采用 CC0 协议开源，欢迎任意复制、修改并用于个人或商业小说创作。
