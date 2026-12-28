# 诗词游戏大门

仓库地址：<https://github.com/huiyu-l/game.git>

一个收集诗词主题小游戏的仓库，目前收录 4 款游戏。根目录的 `index.html` 是**诗词游戏大门（总入口）**，打开一个网址就能看到并进入全部游戏。

![诗词游戏大门界面示意](docs/screenshots/gate-preview.svg)

> 上图为界面结构示意；正式提交前请按 `docs/week12-blind-test.md` 第三节采集真实页面截图，保存为 `docs/screenshots/gate.png` 并替换本行引用。

## 快速开始

启用 GitHub Pages 后，访问诗词游戏大门：

> **<https://huiyu-l.github.io/game/>**

在页面上点任意游戏卡片即可开始玩。未开启 Pages 时，也可按下方「本地运行」启动。

## 游戏列表

| 文件夹 | 游戏名称 | 玩法简介 | 直达 |
| --- | --- | --- | --- |
| `card/` | 拾字成诗 · 诗牌消消 | 掀开未被压住的字牌，凑齐诗句缺字；同结构干扰字自动消除腾位。含新手关、正式关、诗词图鉴、三套古风皮肤与古筝音效 | [进入游戏](https://huiyu-l.github.io/game/card/index.html) |
| `exam/` | 诗词魔法对决 · 古道赶考 | 书生进京赶考，以正字破墨怪；补字、辨错、意境三题轮换，含章节关卡、无尽模式、错题本与道具 | [进入游戏](https://huiyu-l.github.io/game/exam/index.html) |
| `puzzle/` | 诗词华容道 · 移字成篇 | 推动字块归序重现全诗，含 3×3 八句入门局与 4×4 十五句经典局，支持拖动、方向键与限次提示 | [进入游戏](https://huiyu-l.github.io/game/puzzle/index.html) |
| `sword/` | 墨剑诗仙 · 打字降妖 | 输入正字或手写辨字来降妖，含小学、同音形近等关卡 | [进入游戏](https://huiyu-l.github.io/game/sword/index.html) |

> 直达链接依赖 GitHub Pages；未开启 Pages 时，可在本地用浏览器直接打开各文件夹中的 `index.html`。

## 本地运行

只需 Python 3 标准库，无需安装依赖或构建：

```bash
git clone https://github.com/huiyu-l/game.git
cd game
python3 -m http.server 8000
```

浏览器打开 <http://localhost:8000/> 即可进入诗词游戏大门；也可以直接双击根目录 `index.html` 以 `file://` 方式打开（大门内置清单镜像兜底）。

## 验证（提交前必跑）

```bash
python3 tests/check_contract.py     # 校验 games.json 与 schema.json 契约
python3 tests/test_regression.py    # 运行 8 个核心回归用例
```

两条命令均使用 Python 标准库；全部通过即表示首页文件名、4 个游戏入口、卡片跳转链路与契约一致性均正常。

## 目录结构

```text
.
├── index.html               # 诗词游戏大门（总入口）
├── README.md                # 本说明
├── PRD.md                   # 产品需求与三不原则
├── AGENTS.md                # 人机交接契约
├── AI_CHANGE_LOG.md         # AI 单次修改清单
├── DoD.md                   # 功能矩阵与完成标准审计
├── CONTRIBUTING.md          # 贡献与评审指南
├── LICENSE                  # MIT 开源许可证
├── schema.json              # 游戏清单数据契约
├── games.json               # 游戏清单权威数据
├── docs/                    # 各周决策、评审与发布说明
├── tests/                   # 契约校验与回归测试
├── card/index.html          # 拾字成诗 · 诗牌消消
├── exam/index.html          # 诗词魔法对决 · 古道赶考
├── puzzle/index.html        # 诗词华容道 · 移字成篇
└── sword/index.html         # 墨剑诗仙 · 打字降妖
```

## 部署说明

本仓库为纯静态站点，使用 **GitHub Pages** 托管：

1. 确认根目录首页文件名是 `index.html`（**中间没有空格**），否则 Pages 找不到首页。
2. 仓库 **Settings → Pages → Build and deployment**
3. Source 选择 **Deploy from a branch**
4. Branch 选择 `main`，目录选择 **`/ (root)`**，点 **Save**
5. 等待约 1～10 分钟，访问 <https://huiyu-l.github.io/game/>

大门页读取仓库内的 `games.json` 静态清单渲染 4 张游戏卡片，无需构建步骤、无第三方运行时 API 依赖。

## 许可证

本项目采用 [MIT License](LICENSE) 开源，欢迎按 [CONTRIBUTING.md](CONTRIBUTING.md) 提交改进。
