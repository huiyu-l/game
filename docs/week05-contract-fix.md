# 第 5 周 · 契约修复、接口不一致复现与回归记录

> 对应课程「自选作品实践」：审视自选作品的模块结构，将数据流接口抽离为独立的契约定义文件（如 `schema.json` 或接口常量声明），消除硬编码字段隐患。
> Git 落点：将契约变更与模块实现关联为**原子提交**；利用 `git log -S` 追溯破坏契约的关键代码变更。
> 成果纳入 **A4（系统契约规范、AGENTS.md 落地、无损交接验证与个人贡献，8 分）**。

## 一、模块结构审视与硬编码隐患清单

| 位置 | 改造前隐患 | 处理方式 |
| --- | --- | --- |
| `plan-b/index.html` 原 `FALLBACK` | 4 款游戏的 `dir/title/entry/description` 直接硬编码在页面脚本中，易与清单漂移 | 改名为 `EMBEDDED_MANIFEST`，明确为 `games.json` 的镜像兜底，由 `tests/check_contract.py` 校验一致性 |
| 旧方案 A `index.html` 的 `KNOWN_TITLES` / `FALLBACK` | 标题映射与目录列表硬编码，依赖 `<title>` 隐式约定 | 方案 A 已归档为 `docs/plan-a-reference.html`，不进入主链路；主链路统一使用 `schema.json` ＋ `games.json` |
| 游戏清单字段来源 | 没有统一结构定义，字段含义与约束靠口头约定 | 新增 `schema.json` 明确字段、类型、必填项与禁止额外字段 |

## 二、接口不一致复现（做一遍，保留输出作为证据）

在**临时副本或本地测试分支**上故意制造 3 种典型契约破坏，运行校验器观察报错：

```bash
# 1) 备份
cp games.json /tmp/games.json.bak

# 2) 复现 A：把第一项 title 改为空字符串（空值边界）
python3 -c "import json; d=json.load(open('games.json')); d['games'][0]['title']=''; json.dump(d,open('games.json','w'),ensure_ascii=False,indent=2)"
python3 tests/check_contract.py      # 预期：报 games.json#games[0].title 不能为空字符串

# 3) 复现 B：加入契约外字段 score（AI 捏造字段的典型故障）
python3 -c "import json; d=json.load(open('games.json')); d['games'][0]['score']=100; json.dump(d,open('games.json','w'),ensure_ascii=False,indent=2)"
python3 tests/check_contract.py      # 预期：报出现契约外字段 ['score']

# 4) 复现 C：dir 含空格（非法路径，可能导致跳转 404）
python3 -c "import json; d=json.load(open('games.json')); d['games'][0]['dir']='card game'; json.dump(d,open('games.json','w'),ensure_ascii=False,indent=2)"
python3 tests/check_contract.py      # 预期：报 .dir 非法

# 5) 复现 D：破坏镜像一致性（改 games.json 但不同步 EMBEDDED_MANIFEST）
# 预期：报 EMBEDDED_MANIFEST 与 games.json 不一致

# 6) 恢复并回归
cp /tmp/games.json.bak games.json
python3 tests/check_contract.py      # 预期：契约校验通过：4 款游戏……
```

把每次报错与最终通过的输出截图或复制保存，作为「接口不一致复现 → Schema 契约修复 → 回归记录」的 A4 证据。

## 三、修复与回归记录

| 项目 | 结果 |
| --- | --- |
| 契约定义文件 | `schema.json`（JSON Schema 2020-12，禁止额外字段） |
| 权威数据源 | `games.json`（4 款游戏，字段与契约一致） |
| 消费方改造 | `plan-b/index.html` 使用 `EMBEDDED_MANIFEST` 镜像兜底，注释明确禁止手写捏造字段名 |
| 校验器 | `tests/check_contract.py`：`python3 tests/check_contract.py` 一条命令全量校验 |
| 浏览器回归 | 大门渲染 4 张卡片，标题与链接正确：`./card/index.html`、`./exam/index.html`、`./puzzle/index.html`、`./sword/index.html`；状态栏显示「已从 games.json 静态清单加载 · 无第三方 API 请求」 |

## 四、原子提交与契约追溯命令

```bash
# 将契约变更与模块实现关联为一个原子提交
git add schema.json games.json plan-b/index.html tests/check_contract.py docs/schema-contract.md docs/week05-contract-fix.md
git commit -m "fix(contract): extract schema-driven manifest and remove hardcoded fields"

# 追溯破坏契约或引入硬编码的关键代码变更
git log -S "KNOWN_TITLES" --oneline
git log -S "FALLBACK" --oneline
git log -S "score" --oneline
```

> `git log -S "<字符串>"` 会列出该字符串新增或删除的提交，可用于定位「谁在什么时候破坏了字段约定」。

## 五、AI 参与控制面（课程要求）

向 AI 提出后续修改请求时，附带头契约约束，示例提示词：

> 请按 `schema.json` 契约修改 `games.json` 与 `plan-b/index.html`。允许字段仅为 `dir`、`title`、`entry`、`description`，禁止新增或猜测字段名；`entry` 固定为 `index.html`；改动后必须运行 `python3 tests/check_contract.py` 并贴出通过输出。

严禁在提示词中放任 AI「自由设计数据结构」，所有字段名必须来自契约。
