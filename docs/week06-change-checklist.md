# 第 6 周 · 单次修改清单与 AI 防污染实验记录

> 课程「自选作品实践」：在自选作品中建立规范的「单次修改清单」，一次只让 AI 聚焦解决一个明确的小任务，杜绝大范围模糊指令。
> Git 落点：独立实验在临时分支完成；掌握使用 `git checkout -- <file>` 丢弃被并发污染的脏修改。
> AI 参与控制面：严格限定单次提示词的变更范围（Scope Limit），单次只允许修改不超过 2 个相关函数。
> 成果纳入 **A4（8 分）**。

## 一、本周文件

| 文件 | 上传到仓库的位置 | 作用 |
| --- | --- | --- |
| `AI_CHANGE_LOG.md` | 根目录 `AI_CHANGE_LOG.md` | 单次修改清单与防污染军规 |

## 二、临时分支上的对照实验（照做并留证）

```bash
# 1. 建立临时实验分支，避免污染 main
git switch -c exp/ai-scope-control

# 2. 串行模式：按 AI_CHANGE_LOG.md 第三节模板，一次只发 1 个任务
#    例如：只改 index.html 中状态栏的一句文案，限 1 个文件 1 个函数
git diff
git add index.html
git commit -m "docs(ai): serial scope-limited copy tweak"

# 3. 并发污染复现：同时发出 3 个大范围模糊指令，观察交叉覆盖
#    记录耗时、冲突数与需要回退的文件数

# 4. 丢弃被污染的脏修改（未暂存的工作区改动）
git status
git checkout -- <被污染的文件>
git status        # 确认工作区恢复干净

# 5. 回到主干并删除实验分支
git switch main
git branch -d exp/ai-scope-control
```

## 三、对比表（填入真实数据）

| 模式 | 提示词数 | 耗时 | 冲突数 | 返工次数 | 结论 |
| --- | --- | --- | --- | --- | --- |
| 并发模糊指令 | ___ | ___ | ___ | ___ | ___ |
| 串行单次清单 | ___ | ___ | ___ | ___ | ___ |

## 四、证据清单

- [ ] `AI_CHANGE_LOG.md` 已提交，含真实提示词范围与人工审查结论
- [ ] 临时分支 `exp/ai-scope-control` 的创建与删除记录
- [ ] `git checkout -- <file>` 丢弃脏修改前后的 `git status` 输出
- [ ] 并发/串行耗时与冲突数对比数据
- [ ] 个人「AI 交互防污染军规」（见 `AI_CHANGE_LOG.md` 第五节）
