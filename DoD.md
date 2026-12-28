# 诗词游戏大门 · DoD 进度审计与最终冲刺（第 11 周）

> DoD（Definition of Done）三维度：**代码干净、测试通过、文档同步**。
> 依据 `PRD.md` 功能矩阵逐项清点，如实填写，禁止虚报。

## 一、功能矩阵 × DoD 审计表

| 模块 | 代码干净 | 测试通过 | 文档同步 | 真实状态 | 备注 |
| --- | --- | --- | --- | --- | --- |
| `index.html` 诗词游戏大门 | □ 待核查：无注入脚本、无硬编码字段漂移 | □ `test_regression.py` 全绿 | □ README 与 `games.json` 一致 | □ 完成 □ 待收尾 | 必须严格为 `index.html` |
| `card/` 拾字成诗 · 诗牌消消 | □ 无注入脚本、无控制台报错 | □ 核心流程可玩通 | □ README 玩法与截图 | □ 完成 □ 待收尾 | |
| `exam/` 诗词魔法对决 · 古道赶考 | □ 同上 | □ 核心流程可玩通 | □ README 玩法与截图 | □ 完成 □ 待收尾 | |
| `puzzle/` 诗词华容道 · 移字成篇 | □ 同上 | □ 核心流程可玩通 | □ README 玩法与截图 | □ 完成 □ 待收尾 | |
| `sword/` 墨剑诗仙 · 打字降妖 | □ 同上 | □ 核心流程可玩通 | □ README 玩法与截图 | □ 完成 □ 待收尾 | |
| 工程契约 `schema.json` / `games.json` | □ 字段与契约一致 | □ `check_contract.py` 全绿 | □ `docs/schema-contract.md` 同步 | □ 完成 □ 待收尾 | |
| 交接与开源 `AGENTS.md` / `LICENSE` / `README.md` | □ 文件齐备 | □ 命令经实测 | □ 步骤自包含 | □ 完成 □ 待收尾 | |

## 二、提交脉络审查命令

```bash
git log --graph --oneline --all
git log --oneline --stat | head -60
git status --short
python3 tests/test_regression.py
```

核查要点：每个提交信息是否语义化、是否夹带无关改动、是否关联 Issue 号、是否存在「网页整文件上传」导致的大范围覆盖。

## 三、主分支绿色状态确认

- [ ] `python3 tests/check_contract.py` 通过
- [ ] `python3 tests/test_regression.py` 8/8 通过
- [ ] 本地 `python3 -m http.server 8000` 打开大门并逐个点击 4 张卡片通过

## 四、最终冲刺任务拆解（同步到 Milestone `v1.0.0 诗词游戏大门` 看板）

| 优先级 | 任务 | 验收准则 | 负责人 | 状态 |
| --- | --- | --- | --- | --- |
| P0 | 修正首页文件名并开启 Pages | `/` 与 4 个游戏直达均返回 200 | | □ |
| P0 | 清理 4 个游戏注入脚本 | 全仓库无 `inject.js` 引用 | | □ |
| P1 | 完成 README 盲测与截图补充 | 同伴仅凭 README 可在干净环境复现 | | □ |
| P1 | 处理同伴文档改进 PR | 至少 2 处实质评审并合入 | | □ |
| P2 | 打 `v1.0.0-rc1` 与 `v1.0.0` 标签 | 标签存在且对应全绿提交 | | □ |
