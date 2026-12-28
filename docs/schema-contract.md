# 接口契约说明文档（schema.json）

> 对应课程第 5 周：《人月神话》第 4 章「概念完整性」——体系结构先于独立实现，一致性是衡量质量的核心维度。

## 一、为什么需要契约

改造前，游戏清单字段散落在多个位置：大门页里的 `FALLBACK` 数组、`KNOWN_TITLES` 映射、硬编码的目录正则，以及各游戏 `<title>` 的隐式约定。一旦字段改名或增删，很容易出现「A 处改了、B 处没改」的静默不一致，且 AI 在修改代码时可能自行捏造字段名。

现在把数据流接口抽离为单一契约：**`schema.json` 定义结构，`games.json` 提供数据，`plan-b/index.html` 只按契约字段消费，`tests/check_contract.py` 负责校验**。

## 二、数据流与文件职责

| 文件 | 职责 |
| --- | --- |
| `schema.json` | 契约定义（JSON Schema 2020-12）：字段名、类型、必填项、取值约束、禁止额外字段 |
| `games.json` | 符合契约的实际游戏清单数据（唯一权威数据源） |
| `plan-b/index.html` | 消费方：读取 `games.json` 渲染卡片；`EMBEDDED_MANIFEST` 为其镜像兜底（供本地 `file://` 打开），由校验脚本保证与 `games.json` 严格一致 |
| `tests/check_contract.py` | 契约校验器：校验数据合法性、入口文件存在性与镜像一致性 |

数据流：`games.json` →（契约约束 `schema.json`）→ `plan-b/index.html` 渲染 → 用户点击 `./<dir>/<entry>` 进入游戏。

## 三、字段定义

### 顶层对象

| 字段 | 类型 | 必填 | 约束 |
| --- | --- | --- | --- |
| `project` | object | 是 | 不允许额外字段 |
| `games` | array | 是 | 至少 1 条，每款游戏一条记录 |

### `project`

| 字段 | 类型 | 必填 | 约束 |
| --- | --- | --- | --- |
| `name` | string | 是 | 非空，项目名称 |
| `repository` | string | 是 | 非空，仓库地址 |
| `entry` | string | 是 | 固定为 `index.html` |

### `games[]`

| 字段 | 类型 | 必填 | 约束 |
| --- | --- | --- | --- |
| `dir` | string | 是 | 匹配 `^[A-Za-z0-9_-]+$`，全局唯一，对应仓库顶层文件夹名 |
| `title` | string | 是 | 非空，卡片显示的游戏名称 |
| `entry` | string | 是 | 固定为 `index.html`，文件夹内入口文件 |
| `description` | string | 是 | 非空，卡片简介 |

**禁止额外字段**：顶层、`project`、`games[]` 均设置 `additionalProperties: false`，未声明字段一律视为契约违规。

## 四、契约变更流程

1. 先改 `schema.json`（如新增字段），明确类型与约束；
2. 再同步 `games.json` 与 `plan-b/index.html` 的 `EMBEDDED_MANIFEST` 镜像；
3. 运行 `python3 tests/check_contract.py`，必须输出「契约校验通过」；
4. 将上述变更作为**一个原子提交**提交，提交信息写明契约变更原因，例如：
   `fix(contract): add difficulty field to game manifest schema`；
5. 用 `git log -S "<字段名>" --oneline` 追溯该字段的引入或破坏性变更。

## 五、与 AI 协同的硬性约束

向 AI 提出修改请求时，**必须附带本契约**（贴出 `schema.json` 或本文件），并明确：
- 严禁自行捏造、猜测或缩写数据字段名；
- 只允许使用 `dir`、`title`、`entry`、`description` 这四个字段；
- 修改后必须运行 `python3 tests/check_contract.py` 验证通过。

## 六、契约违规示例

```json
// 错误：title 为空、dir 含空格、出现契约外字段 score
{ "dir": "card game", "title": "", "entry": "main.html", "description": "消消乐", "score": 100 }
```

校验器会分别报出 dir 非法、title 为空、entry 不为 index.html、出现契约外字段 `score`，并有针对性的错误信息，便于定位修复。
