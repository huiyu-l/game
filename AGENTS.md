# AGENTS.md · 诗词游戏大门交接契约

> 任何接手者（人或 AI）在开始修改本仓库前，**必须先读完本文件**。本文件是项目意图、边界与操作规范的唯一交接入口。

## 1. 项目意图

- 项目名称：**诗词游戏大门**，仓库 <https://github.com/huiyu-l/game.git>。
- 以古诗词与汉字学习为主题的纯前端轻量小游戏合集，共 4 款游戏 + 1 个总入口大门：
  - `card/`：拾字成诗 · 诗牌消消
  - `exam/`：诗词魔法对决 · 古道赶考
  - `puzzle/`：诗词华容道 · 移字成篇
  - `sword/`：墨剑诗仙 · 打字降妖
- 每款游戏均为单文件 `index.html`，无构建步骤、无后端、无第三方运行时依赖，浏览器直接打开即可游玩。
- 根目录 `index.html` 是「诗词游戏大门」，读取 `games.json` 展示 4 张游戏卡片并跳转；内置 `EMBEDDED_MANIFEST` 作为本地 `file://` 或清单加载失败时的兜底。

## 2. 三不原则（来自 `PRD.md`，必须遵守）

1. **绝不做账号登录、云端存档与付费/广告系统**。
2. **绝不做与诗词、汉字学习无关的题材或功能**（不做 3D 动作、联机对战、全站排行榜等）。
3. **绝不引入需要构建工具或第三方运行时依赖的方案**（不引入 npm 打包、框架 CDN、外部字体或远程脚本，含 `/page/page_comm/inject.js` 编辑器注入脚本）。

任何需求先对照以上三条评估；确需变更时先修改 `PRD.md` 并说明理由，再建立 Issue。

## 3. 接口规范（必须遵守）

- 数据契约文件：`schema.json`（JSON Schema 2020-12，`additionalProperties: false`）。
- 权威清单数据：`games.json`，字段只允许 `project{name,repository,entry}` 与 `games[]{dir,title,entry,description}`。
- `dir` 只允许字母、数字、下划线、连字符；`entry` 固定为 `index.html`；`title`、`description` 非空。
- `index.html` 中的 `EMBEDDED_MANIFEST` 必须是 `games.json` 的**精确镜像**，不得手写捏造字段名或自行增删字段。
- 每次修改数据或大门后必须运行 `python3 tests/check_contract.py`；修改清单 `EMBEDDED_MANIFEST` 后同步校验一致性。

## 4. 关键文件说明

| 路径 | 说明 |
| --- | --- |
| `index.html` | 诗词游戏大门（总入口），消费 `games.json` 并渲染卡片 |
| `games.json` | 4 款游戏的唯一权威清单 |
| `schema.json` | 游戏清单数据流接口契约 |
| `PRD.md` | 功能矩阵、三不原则、验收标准 |
| `AGENTS.md` | 本交接契约，须随仓库版本管理 |
| `AI_CHANGE_LOG.md` | AI 单次修改清单（Scope Limit ≤ 2 个相关函数/文件） |
| `README.md` | 玩法介绍、直达链接、本地运行与 Pages 部署步骤 |
| `LICENSE` | MIT 开源许可证 |
| `tests/check_contract.py` | 契约校验器 |
| `tests/test_regression.py` | 回归测试套件（≥ 5 个核心用例） |
| `DoD.md` | 功能矩阵与「代码干净、测试通过、文档同步」审计 |
| `docs/` | 各周决策记录、评审与发布说明 |
| `card/`、`exam/`、`puzzle/`、`sword/` | 4 款诗词小游戏，各含单文件 `index.html` |

## 5. 运行与测试指令

```bash
# 本地运行（在仓库根目录执行）
python3 -m http.server 8000
# 浏览器打开 http://localhost:8000/

# 契约校验（改数据或大门后必跑）
python3 tests/check_contract.py

# 全量回归测试（提交前必跑）
python3 tests/test_regression.py

# 查看提交脉络
git log --graph --oneline --all
```

## 6. AI 参与控制面（交接者必须遵守）

- **开启新对话时**，首先将本文件全文作为系统上下文载入，确认 AI 复述三不原则与接口规范无误后再下任务。
- 单次提示词限定变更范围（Scope Limit）：**一次只解决一个明确小任务，单次修改不超过 2 个相关函数/文件**，详见 `AI_CHANGE_LOG.md`。
- 涉及清单数据时必须附 `schema.json` 契约约束，严禁 AI 自行捏造字段名。
- 逐行审查 `git diff` 后再提交，禁止未阅读直接 `git commit -a`；改偏了用 `git checkout -- <file>` 丢弃脏修改。
- 严禁为了「迎合 AI 实现」而降低或篡改测试断言预期。

## 7. 提交规范

- 原子提交，使用语义化提交信息：`feat(...)`、`fix(...)`、`docs(...)`、`chore(...)`、`test(...)`。
- 语义化分支名：`feat/issue-12-filter`、`fix/issue-03-gate-filename`。
- 提交信息中关联 Issue 号（如 `#3`），与 `docs/issues.md` 中的看板条目对应。
