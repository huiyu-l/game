#!/usr/bin/env python3
"""诗词游戏大门 · 回归测试套件（8 个核心用例，Python 标准库零依赖）

用法：
    python3 tests/test_regression.py                    # 默认测试脚本上级目录
    python3 tests/test_regression.py --root /path/to/repo # 指定仓库根目录
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path.cwd()


def html_text(path):
    return path.read_text(encoding="utf-8", errors="ignore")


class GateRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = ROOT
        cls.gate = cls.root / "index.html"
        cls.manifest = json.loads((cls.root / "games.json").read_text(encoding="utf-8"))
        cls.games = cls.manifest["games"]

    def test_01_home_filename_normal(self):
        """用例 1（正常输入）：根目录首页严格为 index.html，无带空格变体"""
        self.assertTrue(self.gate.is_file(), "根目录缺少 index.html")
        variants = [p.name for p in self.root.iterdir()
                    if p.is_file() and re.match(r"^index\s+\.html$", p.name, re.I)]
        self.assertEqual(variants, [], f"存在带空格的首页变体：{variants}")

    def test_02_game_entries_exist_and_nonempty(self):
        """用例 2（正常输入）：清单中每款游戏的入口文件均存在且非空"""
        self.assertEqual(len(self.games), 4, "游戏数量应为 4")
        for g in self.games:
            entry = self.root / g["dir"] / g["entry"]
            self.assertTrue(entry.is_file(), f"入口不存在：{entry}")
            self.assertGreater(entry.stat().st_size, 100, f"入口文件内容过小：{entry}")

    def test_03_game_titles_nonempty(self):
        """用例 3（内容完整性）：每个游戏 HTML 含非空 <title>"""
        for g in self.games:
            s = html_text(self.root / g["dir"] / g["entry"])
            m = re.search(r"<title[^>]*>([\s\S]*?)</title>", s, re.I)
            self.assertIsNotNone(m, f"{g['dir']} 缺少 <title>")
            self.assertTrue(re.sub(r"<[^>]+>", "", m.group(1)).strip(),
                            f"{g['dir']} 的 <title> 为空")

    def test_04_embedded_manifest_matches_games_json(self):
        """用例 4（契约一致性）：大门内置镜像与 games.json 完全一致"""
        s = html_text(self.gate)
        self.assertIn("var EMBEDDED_MANIFEST =", s, "大门缺少 EMBEDDED_MANIFEST 镜像")
        m = re.search(r"var EMBEDDED_MANIFEST = (\{[\s\S]*?\n  \});", s)
        self.assertIsNotNone(m, "EMBEDDED_MANIFEST 定义格式不正确")
        self.assertEqual(json.loads(m.group(1)), self.manifest,
                         "EMBEDDED_MANIFEST 与 games.json 不一致")

    def test_05_no_editor_inject_script(self):
        """用例 5（非法残留检测）：所有 HTML 不含编辑器注入脚本"""
        htmls = [self.gate] + [self.root / g["dir"] / g["entry"] for g in self.games]
        for p in htmls:
            self.assertNotIn("/page/page_comm/inject.js", html_text(p),
                             f"{p} 仍包含编辑器注入脚本")

    def test_06_card_links_point_to_existing_entries(self):
        """用例 6（跳转链路）：大门卡片链接模板与清单条目均指向真实入口"""
        s = html_text(self.gate)
        self.assertIn('a.href = "./" + encodeURIComponent(g.dir)', s,
                      "大门缺少基于清单动态生成卡片链接的逻辑")
        for g in self.games:
            target = (self.root / g["dir"] / g["entry"]).resolve()
            self.assertTrue(target.is_file(), f"卡片链接目标不存在：{g['dir']}/{g['entry']}")
            self.assertTrue(str(target).startswith(str(self.root.resolve())),
                            f"卡片链接越界：{g['dir']}/{g['entry']}")

    def test_07_contract_checker_passes(self):
        """用例 7（契约校验器）：python3 tests/check_contract.py 返回 0"""
        script = self.root / "tests" / "check_contract.py"
        self.assertTrue(script.is_file(), "缺少 tests/check_contract.py")
        r = subprocess.run([sys.executable, str(script), "--root", str(self.root)],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_08_empty_title_rejected_in_isolated_copy(self):
        """用例 8（异常路径）：空值 title 必须被契约校验器拦截，且不影响原仓库"""
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            for rel in ("schema.json", "games.json", "index.html"):
                shutil.copy(self.root / rel, tmp / rel)
            (tmp / "tests").mkdir()
            shutil.copy(self.root / "tests" / "check_contract.py", tmp / "tests")
            for g in self.games:
                d = tmp / g["dir"]
                d.mkdir()
                shutil.copy(self.root / g["dir"] / g["entry"], d / g["entry"])
            bad = json.loads((tmp / "games.json").read_text(encoding="utf-8"))
            bad["games"][0]["title"] = ""
            (tmp / "games.json").write_text(json.dumps(bad, ensure_ascii=False, indent=2),
                                            encoding="utf-8")
            r = subprocess.run([sys.executable, str(tmp / "tests" / "check_contract.py"),
                                "--root", str(tmp)], capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0, "空 title 未被拦截")
            self.assertIn("title", r.stdout + r.stderr)


def main():
    global ROOT
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("--root", type=Path, default=None)
    args, remaining = ap.parse_known_args()
    ROOT = (args.root or Path(__file__).resolve().parent.parent).resolve()
    unittest.main(argv=[sys.argv[0]] + remaining, verbosity=2)


if __name__ == "__main__":
    main()
