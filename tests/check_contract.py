#!/usr/bin/env python3
"""校验游戏清单数据（games.json）是否符合 schema.json 契约，
并校验大门页内置镜像兜底（EMBEDDED_MANIFEST）与清单一致。

用法：
    python3 tests/check_contract.py                    # 默认检查脚本上级目录
    python3 tests/check_contract.py --root /path/to/repo # 指定仓库根目录
"""
import argparse
import json
import re
import sys
from pathlib import Path

GAME_FIELDS = {"dir", "title", "entry", "description"}


def fail(msg):
    print("契约校验失败：" + msg, file=sys.stderr)
    sys.exit(1)


def check_object(obj, required, allowed, where):
    if not isinstance(obj, dict):
        fail(f"{where} 必须是对象")
    for key in required:
        if key not in obj:
            fail(f"{where} 缺少必填字段 {key}")
    extra = set(obj) - allowed
    if extra:
        fail(f"{where} 出现契约外字段：{sorted(extra)}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=None, help="仓库根目录")
    args = ap.parse_args()
    ROOT = (args.root or Path(__file__).resolve().parent.parent).resolve()

    schema = json.loads((ROOT / "schema.json").read_text(encoding="utf-8"))
    data = json.loads((ROOT / "games.json").read_text(encoding="utf-8"))

    check_object(schema, ["properties"], {"$schema", "$id", "title", "description", "type", "required", "additionalProperties", "properties"}, "schema.json")
    game_schema = schema["properties"]["games"]["items"]
    check_object(game_schema, ["required"], set(game_schema), "schema.json#/properties/games/items")

    check_object(data, schema["required"], set(schema["properties"]), "games.json")
    project = data["project"]
    check_object(project, schema["properties"]["project"]["required"], set(schema["properties"]["project"]["properties"]), "games.json#project")
    if not isinstance(project["name"], str) or not project["name"].strip():
        fail("project.name 不能为空字符串")
    if not isinstance(project["repository"], str) or not project["repository"].strip():
        fail("project.repository 不能为空字符串")
    if project["entry"] != "index.html":
        fail("project.entry 必须为 index.html")

    games = data["games"]
    if not isinstance(games, list) or not games:
        fail("games 必须是非空数组")
    seen = set()
    for i, g in enumerate(games):
        where = f"games.json#games[{i}]"
        check_object(g, game_schema["required"], GAME_FIELDS, where)
        if not isinstance(g["dir"], str) or not re.match(r"^[A-Za-z0-9_-]+$", g["dir"]):
            fail(f"{where}.dir 非法：只允许字母、数字、下划线和连字符")
        if g["dir"] in seen:
            fail(f"{where}.dir 重复：{g['dir']}")
        seen.add(g["dir"])
        for field in ("title", "description"):
            if not isinstance(g[field], str) or not g[field].strip():
                fail(f"{where}.{field} 不能为空字符串")
        if g["entry"] != "index.html":
            fail(f"{where}.entry 必须为 index.html")
        entry_path = ROOT / g["dir"] / g["entry"]
        if not entry_path.is_file():
            fail(f"{where} 指向的文件不存在：{g['dir']}/{g['entry']}")

    # 校验大门页内置镜像兜底与 games.json 一致，防止字段漂移
    gate = ROOT / "index.html"
    if not gate.is_file():
        gate = ROOT / "plan-b" / "index.html"
    if gate.is_file():
        m = re.search(r"var EMBEDDED_MANIFEST = (\{[\s\S]*?\n  \});", gate.read_text(encoding="utf-8"))
        if not m:
            fail(f"{gate.relative_to(ROOT)} 缺少 EMBEDDED_MANIFEST 定义")
        embedded = json.loads(m.group(1))
        if embedded != data:
            fail(f"{gate.relative_to(ROOT)} 的 EMBEDDED_MANIFEST 与 games.json 不一致，请同步后再提交")

    print(f"契约校验通过：{len(games)} 款游戏，字段与 schema.json 一致，入口文件均存在，内置镜像一致。")


if __name__ == "__main__":
    main()
