# Contributing · 参与改进

[Open an issue](https://github.com/mimonovel/long-form-novel-templates/issues) with the sheet number, language, tool, a fictional example and the expected outcome. Keep unpublished drafts and JSON backups private.

For changes, update both languages, match the fields in continuity.html and keep one decision per field. Run `python3 tools/package.py` with Python 3.9+ to check links, compare headers and build both archives in dist/. Do not commit generated downloads.

Before a release, test the example at chapters 47 and 52. Change a row, tick a check, save JSON, reopen and compare the Markdown export. Check both languages and confirm no network dependency. Contributions are shared under [CC0 1.0](./LICENSE). Only submit material you can share on those terms.

## 中文

[反馈问题](https://github.com/mimonovel/long-form-novel-templates/issues)时请提供表号、语言、使用工具、虚构示例和预期结果。请勿提交未发表的原稿或私人 JSON 存档。

改动字段时请同步中英文、台账和示例。使用 Python 3.9 或更新版本运行 `python3 tools/package.py`，检查链接、核对表头并在 dist/ 下生成两份压缩包。生成的文件无需提交。

发布前，用示例对比第 47 和 52 章的提醒。编辑一行、勾选检查项、保存并重新打开 JSON，核对 Markdown 导出。两种语言都要离线试用。请仅贡献可按 [CC0 1.0](./LICENSE) 分享的材料。
