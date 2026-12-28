# 第 4 周 · 双分支方案决斗可执行步骤

> 前置：已把本批文件下载到本地一个文件夹（含 `index.html`、`plan-b/index.html`、`games.json`、`schema.json`、`docs/week04-mvp-decision.md`）。
> 命令均在项目根目录执行；**先定评价标准再跑对比**（见 `docs/week04-mvp-decision.md` 第三节）。

## 0. 准备本地仓库与共同基线

```bash
git clone https://github.com/huiyu-l/game.git
cd game
git status
git log --oneline | head -5     # 记录共同基线 commit，作为 A3 证据
```

## 1. 方案 A 分支：动态 API 发现

```bash
git switch -c feat/plan-a-api
# 将准备好的方案 A 文件覆盖到根目录：index.html（动态 API 版）
cp /path/to/files/index.html ./index.html
git rm "index .html"            # 删除带空格的旧首页
git add index.html
git commit -m "feat(gate): plan-a dynamic API discovery"
git switch main
```

## 2. 方案 B 分支：静态清单驱动

```bash
git switch -c feat/plan-b-manifest
# 将方案 B 文件覆盖/放入根目录
cp /path/to/files/plan-b/index.html ./index.html
cp /path/to/files/games.json ./games.json
cp /path/to/files/schema.json ./schema.json
git rm "index .html"
git add index.html games.json schema.json
git commit -m "feat(gate): plan-b static manifest with schema contract"
git switch main
```

## 3. 统一基准测试（先填标准，再实测）

按 `docs/week04-mvp-decision.md` 第三节的 6 项指标逐项测量：

```bash
# 在每个分支上分别启动本地服务并测试
git switch feat/plan-a-api
python3 -m http.server 8000
# 浏览器无痕访问 http://localhost:8000/ ，Network 面板记录请求数与耗时，逐一点开 4 张卡片
# Ctrl+C 停止后切换另一分支
git switch feat/plan-b-manifest
python3 -m http.server 8000
# 同样记录并验证 4 张卡片
git switch main
```

把实测数字填入 `docs/week04-mvp-decision.md` 第四节对比表。

## 4. 合并优胜分支并归档废弃方案

以方案 B 胜出为例：

```bash
git switch main
git merge --no-ff feat/plan-b-manifest -m "merge: adopt plan-b static manifest gate"

# 归档方案 A 核心实现，保留探索证据
mkdir -p docs
git show feat/plan-a-api:index.html > docs/plan-a-reference.html
git add docs/plan-a-reference.html docs/week04-mvp-decision.md
git commit -m "docs(a3): record plan comparison and archive plan-a"

# 删除已合并分支用 -d；未合并的方案 A 需先归档再用 -D，并在 A3 说明中记录理由
git branch -d feat/plan-b-manifest
git branch -D feat/plan-a-api
```

## 5. 留存取证

```bash
git log --graph --oneline --all      # 共同基线、双分支、合并与取舍脉络
git branch -a
git remote -v                        # 第 3 周远程关联证据
```

## 6. 推送到 GitHub（需要你自己的账号凭证）

```bash
git push -u origin main
```

> 公共电脑上请勿保存密码或生成长期令牌；直接推送按提示输入凭据即可，完成后退出 GitHub 登录。
> 若你最后选择「一次性上传文件」而不在本地跑分支，也可以把 `docs/week04-mvp-decision.md` 与 `plan-b/index.html`、`games.json`、`schema.json` 一并上传，并自行在 GitHub 网页上用 `main` 与临时分支复现上述对比流程。
