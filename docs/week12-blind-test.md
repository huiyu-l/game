# 第 12 周 · 开源许可、README 完善与同伴盲测复现

> 对应作业：**A6（阶段可验证交付、同伴盲测复现、README 完善与开源许可证配置，8 分）**。

## 一、本周文件

| 文件 | 上传到仓库的位置 | 作用 |
| --- | --- | --- |
| `LICENSE` | 根目录 `LICENSE` | MIT 开源许可证 |
| `README.md` | 根目录 `README.md` | 图文并茂、步骤自包含的使用说明 |
| `CONTRIBUTING.md` | 根目录 `CONTRIBUTING.md` | 贡献、评审与文档改进 PR 流程 |
| 本文件 | `docs/week12-blind-test.md` | 同伴盲测复现步骤、截图采集与候选版打标 |

## 二、同伴盲测复现（实测后填写）

把仓库地址发给同伴，**不口头补充任何操作**，只让他按 `README.md` 从零完成：

```bash
git clone https://github.com/huiyu-l/game.git
cd game
python3 -m http.server 8000
python3 tests/check_contract.py
python3 tests/test_regression.py
```

| 盲测检查项 | 同伴结果 | 反馈 / 待改进 |
| --- | --- | --- |
| 打开 `http://localhost:8000/` 看到 4 张卡片 | □ 通过 □ 失败 | |
| 逐个点击 4 张卡片进入游戏 | □ 通过 □ 失败 | |
| 两条验证命令全绿 | □ 通过 □ 失败 | |
| 文档命令与参数无需额外解释 | □ 通过 □ 失败 | |
| 截图与界面一致 | □ 通过 □ 失败 | |

## 三、真实截图采集（补入 README）

```bash
python3 -m http.server 8000
# 浏览器打开 http://localhost:8000/ ，截全屏保存为 docs/screenshots/gate.png
# 再分别截 4 款游戏主界面，保存为 docs/screenshots/<dir>.png
```

> README 中每条命令、参数与截图必须经你在真实环境实测；不得虚构截图或使用 AI 生成的假界面图。

## 四、处理同伴文档改进 PR 与候选版本打标

```bash
# 在 GitHub 评审并合入同伴的文档改进 PR 后，本地拉取
git pull origin main
python3 tests/test_regression.py      # 合并后必须全绿

# 发布候选版本标签
git tag -a v1.0.0-rc1 -m "Release candidate v1.0.0-rc1"
git push origin v1.0.0-rc1
```

## 五、A6 证据清单

- [ ] `LICENSE` 已提交，README 底部已链接
- [ ] README 含真实截图、游戏列表、逐步本地运行与 Pages 部署说明
- [ ] 同伴盲测复现记录与反馈 Issue
- [ ] 同伴文档改进 PR 的评审互动与合入记录
- [ ] `v1.0.0-rc1` 标签已创建并推送
