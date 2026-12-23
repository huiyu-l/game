# 游戏大门 · huiyu-l/game

一个收集小游戏的仓库。根目录的 `index.html` 是**游戏大门（总入口）**，打开一个网址就能看到并进入仓库里的所有游戏。

## 快速开始

启用 GitHub Pages 后，访问大门网址：

> **<https://huiyu-l.github.io/game/>**

在页面上点任意游戏卡片即可开始玩。

## 游戏列表

| 文件夹      | 游戏名称        | 玩法简介                                                            | 直达                                            |
| -------- | ----------- | --------------------------------------------------------------- | --------------------------------------------- |
| `card/`  | 拾字成诗 · 诗牌消消 | 掀开未被压住的字牌，凑齐诗句缺字；同结构干扰字自动消除腾位。含新手关、正式关、诗词图鉴、三套古风皮肤与古筝音效，单文件离线可玩 | [进入游戏](https://huiyu-l.github.io/game/card/)  |
| `sword/` | 墨剑诗仙 · 打字降妖 | 听写/输入正字或手写辨字来降妖，含小学、同音形近等关卡                                     | [进入游戏](https://huiyu-l.github.io/game/sword/) |

> 以上直达链接同样依赖 GitHub Pages；未开启 Pages 时，可在本地用浏览器直接打开各文件夹中的 `index.html`。

## 目录结构

```text
.
├── index.html          # 大门首页（游戏总入口）
├── README.md           # 本说明
├── card/
│   └── index.html      # 拾字成诗 · 诗牌消消
└── sword/
    └── index.html      # 墨剑诗仙 · 打字降妖
```

## 部署说明

本仓库为纯静态站点，使用 **GitHub Pages** 托管：

1. 仓库 **Settings → Pages → Build and deployment**
2. Source 选择 **Deploy from a branch**
3. Branch 选择 `main`，目录选择 **`/ (root)`**，点 **Save**
4. 等待约 1～10 分钟，访问 <https://huiyu-l.github.io/game/>

游戏均为单文件纯前端页面，不依赖后端服务；大门页通过 GitHub 公开 REST API（`git/trees/main?recursive=1`）动态读取目录，无需构建步骤或额外配置。
