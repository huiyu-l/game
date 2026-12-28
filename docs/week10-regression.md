# 第 10 周 · 回归测试、真实 Bug 修复与撤销语义

> 对应作业：**A5（8 分）**——范围控制、MR 评审、回归测试套件与真实 Bug 修复。

## 一、8 个核心用例与覆盖场景

| 用例 | 场景类别 | 断言内容 |
| --- | --- | --- |
| 01 首页文件名 | 正常输入 | 根目录仅 `index.html`，不存在 `index .html` 变体 |
| 02 游戏入口存在 | 正常输入 | 4 款游戏的 `dir/index.html` 存在且非空 |
| 03 标题完整性 | 内容完整性 | 每个游戏 HTML 含非空 `<title>` |
| 04 镜像一致性 | 契约/边界 | `EMBEDDED_MANIFEST` 与 `games.json` 完全一致 |
| 05 注入脚本残留 | 非法残留 | 所有 HTML 不含 `/page/page_comm/inject.js` |
| 06 卡片跳转链路 | 端到端 | 大门基于清单生成卡片链接的逻辑存在，且清单每项的入口文件真实存在、未越界 |
| 07 契约校验器 | 回归 | `python3 tests/check_contract.py` 返回 0 |
| 08 空值拦截 | 异常路径 | 隔离副本中把 `title` 置空，校验器必须报错；不污染原仓库 |

运行命令：`python3 tests/test_regression.py`，保存全绿输出作为 A5 证据。

## 二、真实 Bug 修复流程（AI 说修好了，怎样确认）

```bash
# 1. 先跑测试，定位真实失败用例（不要听信口头「已修复」）
python3 tests/test_regression.py

# 2. 按 AI_CHANGE_LOG.md 单次范围修复，逐行审查 diff
git diff
python3 tests/test_regression.py      # 必须全绿

# 3. 若需把后续修补并入上一个提交（未推送时）
git add tests/test_regression.py
git commit --fixup <上一个提交号>
git rebase --autosquash -i <上一个提交的父提交>   # 仅在本地未推送时使用

# 4. 若已推送，用 git revert 产生一个新的撤销提交，保留历史语义
git revert <错误提交号>
git commit -m "fix: revert broken contract change (#x)"
```

## 三、`git restore` 与 `git revert` 的历史语义差异

| 命令 | 作用对象 | 是否产生新提交 | 适用场景 |
| --- | --- | --- | --- |
| `git checkout -- <file>` / `git restore <file>` | 工作区未暂存改动 | 否 | 丢弃 AI 改偏的脏修改（第 6 周） |
| `git revert <commit>` | 已提交的历史提交 | **是**（新增一条撤销提交） | 已推送的错误提交，需要保留完整历史轨迹 |
| `git reset --hard <commit>` | 分支指针 | 否（直接回退指针） | 仅本地未推送时慎用，会丢弃后续提交 |

## 四、AI 参与控制面

**严禁为了「迎合 AI 实现」而降低或篡改测试用例的断言预期。** 若测试失败，要么修代码，要么在人工审查后证明需求确实变更并同步更新 `PRD.md`、契约与文档，且写明理由。
