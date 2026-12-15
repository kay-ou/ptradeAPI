"""Build the version-aware API index from archived original documents."""

import argparse
import ast
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {"community": "Ptrade社区.md", "guosheng": "Ptrade国盛.md", "dongguan": "Ptrade东莞.md", "shanxi": "Ptrade山西.md"}
NAMES = {"community": "社区 V005", "guosheng": "国盛 V016", "dongguan": "东莞 V041", "shanxi": "山西 V03.000"}
FRAMEWORK = {"initialize", "before_trading_start", "handle_data", "after_trading_end", "tick_data", "on_order_response", "on_trade_response"}


def heading_slug(text):
    text = text.replace("\\", "").replace("`", "").lower()
    return re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", text))


def inventory(root=ROOT):
    versions = {}
    for version, filename in SOURCES.items():
        path = root / "docs/original" / filename
        text = path.read_text(encoding="utf-8")
        lines = [line.replace("\\_", "_") for line in text.splitlines()]
        headings, slug_counts = [], {}
        in_code = False
        for index, line in enumerate(lines):
            if line.startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            match = re.match(r"^(#{1,6})\s+([A-Za-z][A-Za-z0-9_]*)(.*)", line)
            if match:
                slug = heading_slug(match[2] + match[3])
                count = slug_counts.get(slug, 0)
                slug_counts[slug] = count + 1
                headings.append((index, len(match[1]), match[2], slug + (f"-{count}" if count else "")))
        apis = {}
        for start, depth, api, anchor in headings:
            end = next((index for index, level, _, _ in headings if index > start and level <= depth), len(lines))
            section = "\n".join(lines[start:end])
            example = re.search(r"(?m)^#{1,6} 示例", section)
            contract = section[:example.start()] if example else section
            signature = re.search(r"(?m)^" + re.escape(api) + r"\([^\n]*\)", contract)
            if not signature:
                continue
            try:
                call = ast.parse(signature[0], mode="eval").body
            except SyntaxError:
                continue
            if not isinstance(call, ast.Call):
                continue
            mode = re.search(r"(?m)^#{1,6} 使用场景\s*\n+([^\n]+)", contract)
            entry = {"signature": signature[0], "mode": mode[1] if mode else "", "line": start + 1,
                     "anchor": anchor, "kind": "framework" if api in FRAMEWORK else "api"}
            if api in apis:
                entry["variants"] = [*apis[api].get("variants", []), {k: v for k, v in apis[api].items() if k != "variants"}]
            apis[api] = entry
        versions[version] = {"label": NAMES[version], "version": re.search(r"PBOXQT[\w.]+", text)[0],
                             "source": "docs/original/" + filename, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "apis": apis}
    return versions


def render(versions):
    apis = sorted(set().union(*(set(version["apis"]) for version in versions.values())))
    lines = ["# 按 API 名称检索", "", "先选择券商版本，再查看该版本的签名与原文。`—` 表示该份原文未列出接口，不等同于对其他部署环境作判断。", "",
             "[文档入口](README.md) · [版本对照](versions/comparison.md) · [按功能查找](api-reference/README.md)", "",
             "## 快速定位", ""]
    lines.extend("- [" + api + "](#" + api.lower() + ")" for api in apis)
    for api in apis:
        lines.extend(["", "## " + api, "", "| 版本 | 使用场景 | 原文签名 | 详情 |", "|---|---|---|---|"])
        for key, version in versions.items():
            entry = version["apis"].get(api)
            if entry is None:
                lines.append(f"| {version['label']} | — | — | — |")
            else:
                target = "original/" + SOURCES[key] + "#" + entry["anchor"]
                mode = entry["mode"].replace("|", "\\|")
                lines.append(f"| {version['label']} | {mode} | `{entry['signature']}` | [原文]({target}) |")
                for variant in entry.get("variants", []):
                    target = "original/" + SOURCES[key] + "#" + variant["anchor"]
                    lines.append(f"| {version['label']} 同名变体 | {variant['mode']} | `{variant['signature']}` | [原文]({target}) |")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    versions = inventory()
    outputs = {ROOT / "docs/api-index.md": render(versions), ROOT / "docs/versions/api-inventory.json": json.dumps(versions, ensure_ascii=False, indent=2) + "\n"}
    if args.check:
        stale = [str(path.relative_to(ROOT)) for path, text in outputs.items() if not path.exists() or path.read_text(encoding="utf-8") != text]
        if stale:
            raise SystemExit("Outdated generated files: " + ", ".join(stale))
        print("API index and version inventory match the original documents.")
    else:
        for path, text in outputs.items():
            path.write_text(text, encoding="utf-8")
        print("Generated the four-version API index and inventory.")


if __name__ == "__main__":
    main()
