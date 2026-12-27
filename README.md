# 诗词游戏大门

仓库地址：<https://github.com/huiyu-l/game.git>

一个收集诗词主题小游戏的仓库，目前收录 4 款游戏。根目录的 `index.html` 是**诗词游戏大门（总入口）**，打开一个网址就能看到并进入全部游戏。

## 快速开始

启用 GitHub Pages 后，访问诗词游戏大门：

> **<https://huiyu-l.github.io/game/>**

在页面上点任意游戏卡片即可开始玩。

## 游戏列表

| 文件夹       | 游戏名称          | 玩法简介                                                    | 直达                                             |
| --------- | ------------- | ------------------------------------------------------- | ---------------------------------------------- |
| `card/`   | 拾字成诗 · 诗牌消消   | 掀开未被压住的字牌，凑齐诗句缺字；同结构干扰字自动消除腾位。含新手关、正式关、诗词图鉴、三套古风皮肤与古筝音效 | [进入游戏](https://huiyu-l.github.io/game/card/)   |
| `exam/`   | 诗词魔法对决 · 古道赶考 | 书生进京赶考，以正字破墨怪；补字、辨错、意境三题轮换，含章节关卡、无尽模式、错题本与道具            | [进入游戏](https://huiyu-l.github.io/game/exam/)   |
| `puzzle/` | 诗词华容道 · 移字成篇  | 推动字块归序重现全诗，含 3×3 八句入门局与 4×4 十五句经典局，支持拖动、方向键与限次提示        | [进入游戏](https://huiyu-l.github.io/game/puzzle/) |
| `sword/`  | 墨剑诗仙 · 打字降妖   | 输入正字或手写辨字来降妖，含小学、同音形近等关卡                                | [进入游戏](https://huiyu-l.github.io/game/sword/)  |

> 以上直达链接依赖 GitHub Pages；未开启 Pages 时，可在本地用浏览器直接打开各文件夹中的 `index.html`。

## 目录结构

```text
.
├── index.html          # 诗词游戏大门（总入口）
├── README.md           # 本说明
├── card/
│   └── index.html      # 拾字成诗 · 诗牌消消
├── exam/
│   └── index.html      # 诗词魔法对决 · 古道赶考
├── puzzle/
│   └── index.html      # 诗词华容道 · 移字成篇
└── sword/
    └── index.html      # 墨剑诗仙 · 打字降妖
```

## 部署说明

本仓库为纯静态站点，使用 **GitHub Pages** 托管：

1. 确认根目录首页文件名是 `index.html`（**中间没有空格**），否则 Pages 找不到首页。
2. 仓库 **Settings → Pages → Build and deployment**
3. Source 选择 **Deploy from a branch**
4. Branch 选择 `main`，目录选择 **`/ (root)`**，点 **Save**
5. 等待约 1～10 分钟，访问 <https://huiyu-l.github.io/game/>

游戏均为单文件纯前端页面，不依赖后端服务；大门页通过 GitHub 公开 REST API（`git/trees/main?recursive=1`）动态读取目录，无需构建步骤或额外配置。

## 本地运行

```bash
git clone https://github.com/huiyu-l/game.git
cd game
python3 -m http.server 8000
```

浏览器打开 <http://localhost:8000/> 即可进入诗词游戏大门。
