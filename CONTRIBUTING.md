# 贡献指南（CONTRIBUTING）

感谢愿意改进「诗词游戏大门」。提交前请先阅读 [AGENTS.md](../AGENTS.md) 与 [PRD.md](../PRD.md) 的三不原则。

## 提交流程

1. 从 `main` 切语义化分支：`feat/issue-<编号>-<短描述>` 或 `docs/issue-<编号>-<短描述>`。
2. 一次只做一个明确小任务，单次修改不超过 2 个相关函数/文件，并登记到 `AI_CHANGE_LOG.md`。
3. 提交前必跑：
   ```bash
   python3 tests/check_contract.py
   python3 tests/test_regression.py
   ```
4. 逐行审查 `git diff` 后再 `git add`，提交信息使用语义化前缀并关联 Issue 号，例如 `docs(readme): add local run steps (#12)`。
5. 发起 Pull Request，按 `docs/peer-review-checklist.md` 填写变更范围与验证结果，等待至少 2 处实质评审意见并处理后再合入。

## 文档改进 PR 特别说明

- README 中每一条终端命令、参数说明与截图都必须经**真实环境实测**，不得凭空编写。
- 若补充截图，请把真实截图放入 `docs/screenshots/`，并在 PR 描述中说明采集环境与步骤。
