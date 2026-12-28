# 规范 PR / MR 描述模板与评审清单

> 平台对应：GitLab MR ↔ GitHub Pull Request。

## 一、PR 描述模板（复制填写）

```markdown
## 关联 Issue
Closes #<编号>

## 本次变更范围（≤ 2 个相关文件/函数）
- <文件 A>：<改动点>
- <文件 B>：<改动点>

## 为什么改
<一句话说明问题与依据，引用 PRD.md / schema.json / Issue 验收准则>

## 如何验证
- [ ] python3 tests/check_contract.py
- [ ] python3 tests/test_regression.py
- [ ] 本地启动 python3 -m http.server 8000 并点击 4 张卡片验证跳转

## 截图 / 输出
<粘贴终端通过输出或页面截图>
```

## 二、两处有实质内容的评审意见示例（真实可对照）

### 意见 1：大门卡片链接在 `file://` 下无法打开目录

- **位置**：`index.html` 卡片跳转链接
- **问题**：使用 `./card/` 这类目录链接，在本地双击 `index.html`（`file://`）时不会自动定位到 `card/index.html`；在 GitHub Pages 上可用，但 README 承诺「本地双击可玩」。
- **建议**：统一改为 `./<dir>/index.html`（Pages 与本地均有效），并补一条本地验证步骤。
- **回应与合入**：作者改为显式 `index.html` 后，评审者复测 4 个链接全通过，再点 Approve / Merge。

### 意见 2：编辑器注入脚本造成 404

- **位置**：`card/index.html` 等 4 个游戏文件顶部
- **问题**：`<script src="/page/page_comm/inject.js"></script>` 是资料库编辑器注入，公开部署后请求 404，与 `PRD.md` 三不原则第 3 条冲突。
- **建议**：删除这 4 行，回归确认游戏功能不受影响。
- **回应与合入**：作者删除并贴出 `grep -r "inject.js"` 无结果的终端输出，评审者复测后合入。

## 三、评审自检清单

- [ ] 变更是否超出 PR 声明的范围（对照 `AI_CHANGE_LOG.md`）
- [ ] 是否违反 `PRD.md` 三不原则
- [ ] 是否遵守 `schema.json` 契约、未捏造字段
- [ ] 是否运行契约校验与回归测试并贴出输出
- [ ] 是否更新了 `README.md` / `DoD.md` 等对应文档

## 四、合并冲突标记解读与解决流程

```text
<<<<<<< HEAD
当前分支（main）的内容
=======
待合并分支的改动内容
>>>>>>> feat/issue-xx-xxx
```

```bash
# 1. 合并出现冲突时，先查看冲突文件列表
git status

# 2. 逐个打开冲突文件，人工决定保留哪一侧或融合两者
#    删除 <<<<<<< / ======= / >>>>>>> 标记，保留正确代码

# 3. 解决后标记已解决并提交
git add <冲突文件>
git commit -m "merge: resolve conflict in index.html (#x)"

# 4. 合并后必须跑全量回归，确认无破坏
python3 tests/check_contract.py
python3 tests/test_regression.py
```
