# 第 13 周 · 终期工程封包说明（A8）

> 完成终期打标与归档，交付一个「别人能够继续」的完整工程。

## 一、终期封包命令

```bash
# 1. 确认工作区干净、全量回归 100% 通过
git status --short
python3 tests/check_contract.py
python3 tests/test_regression.py

# 2. 终期打标（应在 v1.0.0-rc1 之后）
git tag -a v1.0.0 -m "Release v1.0.0"
git push origin v1.0.0

# 3. 生成最终工程归档包（A8 附件，不提交进仓库，.gitignore 已排除 release-*.zip）
git archive --format=zip -o release-v1.0.0.zip v1.0.0

# 4. 核验归档内容
unzip -l release-v1.0.0.zip | head -40
```

## 二、交付物清单（核对）

| 类别 | 文件 | 说明 |
| --- | --- | --- |
| 作品本体 | `index.html`、`card/`、`exam/`、`puzzle/`、`sword/` | 大门 + 4 款诗词游戏 |
| 产品与交接 | `PRD.md`、`AGENTS.md`、`README.md`、`CONTRIBUTING.md`、`DoD.md` | 三不原则、交接契约、使用与贡献说明 |
| 数据与契约 | `schema.json`、`games.json`、`AI_CHANGE_LOG.md` | 数据流接口、权威清单、单次修改清单 |
| 质量保障 | `tests/check_contract.py`、`tests/test_regression.py` | 契约校验与 8 用例回归 |
| 许可与文档 | `LICENSE`、`docs/`、`AI_COLLAB_REPORT.md` | 开源许可、各周决策记录、A7 复盘 |
| 版本标记 | `v1.0.0-rc1`、`v1.0.0` | 候选版与正式版标签 |
| 归档包 | `release-v1.0.0.zip` | `git archive` 生成的终期工程包 |

## 三、终期验收记录（实测后填写）

- [ ] `python3 tests/check_contract.py`：____
- [ ] `python3 tests/test_regression.py`：____ / 8 通过
- [ ] GitHub Pages `https://huiyu-l.github.io/game/`：□ 200 □ 未开启
- [ ] 4 个游戏直达链接：□ 全部可玩
- [ ] `git tag -l` 显示 `v1.0.0-rc1`、`v1.0.0`：□ 是
- [ ] `release-v1.0.0.zip` 解压后能直接运行大门：□ 是

## 四、第 14 周现场实操考核准备（课外学习）

回顾全套工程方法与终端操作：`git status`、`git diff`、`git add`、`git commit -m`、`git switch -c`、`git merge`、`git restore`、`git revert`、`git tag`、`git archive`、`git log --graph --oneline`，以及冲突标记解读与合并后回归验证。
