# 诗词游戏大门 · Issue 看板与 Milestone 冻结清单

> 平台对应：课程原文为校内 GitLab Issue/Milestone，本项目经确认在 GitHub 等价执行。
> 以下每条可直接复制到 GitHub「New issue」；**Milestone 统一命名为 `v1.0.0 诗词游戏大门`**。

## 一、Milestone `v1.0.0 诗词游戏大门` 冻结范围（共 8 项）

| 编号 | 标题 | 标签 | 验收准则（Acceptance Criteria） | 对应分支 |
| --- | --- | --- | --- | --- |
| #1 | 修正首页文件名 `index .html` → `index.html` | `bug`, `P0` | 根目录仅存在 `index.html`；GitHub Pages 能打开大门，4 张卡片可跳转 | `fix/issue-01-gate-filename` |
| #2 | 清理 4 个游戏中的编辑器注入脚本 | `chore`, `P0` | `grep -r "page_comm/inject.js" .` 无结果；浏览器控制台无相关 404 | `chore/issue-02-remove-inject` |
| #3 | 补齐 `.gitignore` 与本地基线提交 | `chore`, `P1` | `.gitignore` 覆盖系统缓存/日志/Python 缓存；`git status` 干净 | `chore/issue-03-gitignore` |
| #4 | 补充 `PRD.md` 三不原则 | `documentation`, `P1` | 根目录存在 `PRD.md`，三条「绝不」明确编号且与代码一致 | `docs/issue-04-prd` |
| #5 | 建立 `schema.json` 与 `games.json` 契约 | `enhancement`, `P1` | `python3 tests/check_contract.py` 通过；禁止契约外字段 | `feat/issue-05-contract` |
| #6 | 大门改为静态清单驱动并保留镜像兜底 | `enhancement`, `P1` | 大门展示 4 款游戏；本地 `file://` 打开也能显示 4 张卡片 | `feat/issue-06-manifest-gate` |
| #7 | 编写 `AGENTS.md` 交接契约 | `documentation`, `P2` | 含项目意图、三不原则、接口规范、关键文件、运行测试指令 | `docs/issue-07-agents` |
| #8 | 新增 ≥5 用例回归测试脚本 | `test`, `P2` | `python3 tests/test_regression.py` 一条命令全绿，覆盖正常/空值/非法边界 | `test/issue-08-regression` |

> `#1`、`#2`、`#3`、`#4`、`#5`、`#6`、`#7`、`#8` 为建议编号；实际创建后请以 GitHub 分配的编号为准，同步替换分支名与提交信息中的编号。

## 二、冻结之外（明确不做，写入「技术拒绝函」Issue）

### Issue #99 ·【技术拒绝函】不做云端排行榜与 3D 动作特效

- **提出的需求**：希望增加全站云端排行榜、3D 过关动画，提升趣味性。
- **影响面分析**：需要后端存储、账号体系、第三方图形库与构建工具，改动涉及 4 款游戏全部入口与大门，破坏「单文件纯前端」交付形态。
- **技术代价**：引入运维与隐私风险，同伴无法在干净环境凭 README 复现；与 `PRD.md` 三不原则第 1、2、3 条全部冲突。
- **决策**：**拒绝**，不纳入 `v1.0.0 诗词游戏大门` Milestone；关闭理由 `not planned`。
- **替代方案**：在现有单文件内优化题库与本地成绩反馈，不引入任何外部依赖。

## 三、语义化分支与提交关联规范

```bash
# 分支名：feat/issue-<编号>-<短描述>
git switch -c fix/issue-01-gate-filename

# 提交信息关联 Issue 号（合并后自动关闭对应 Issue）
git commit -m "fix(gate): rename home page to index.html (#1)"

# 合并 PR 描述中写 Closes #1，GitHub 会自动将 Issue 关联到该 PR
```
