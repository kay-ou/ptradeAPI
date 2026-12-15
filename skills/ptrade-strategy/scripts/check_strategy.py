"""Check Ptrade strategy syntax, imports and source-documented API availability."""

import argparse
import ast
import hashlib
import json
from pathlib import Path

BLOCKED = frozenset({
    "os", "sys", "io", "subprocess", "shutil", "socket", "http", "urllib",
    "ctypes", "signal", "importlib", "runpy", "code", "codeop",
})
CALLBACKS = {"initialize", "before_trading_start", "handle_data", "after_trading_end",
             "tick_data", "on_order_response", "on_trade_response"}
UNSAFE_CALLS = frozenset({"__import__", "eval", "exec", "compile", "breakpoint"})


def find_docs_root():
    candidates = [Path.cwd(), *Path.cwd().parents, *Path(__file__).resolve().parents]
    for candidate in candidates:
        if (candidate / "docs/versions/api-inventory.json").is_file():
            return candidate
    return None


def check(source, broker, python_version, mode, docs_root):
    errors = []
    version = tuple(map(int, python_version.split(".")))
    try:
        tree = ast.parse(source, feature_version=version)
    except SyntaxError as error:
        return [f"line {error.lineno}: unsupported syntax: {error.msg}"]
    inventory_path = docs_root / "docs/versions/api-inventory.json"
    try:
        document = json.loads(inventory_path.read_text(encoding="utf-8"))[broker]
        original = docs_root / document["source"]
        if hashlib.sha256(original.read_bytes()).hexdigest() != document["sha256"]:
            errors.append("API inventory is stale; regenerate it from original documents")
    except (OSError, KeyError, ValueError) as error:
        return [f"cannot read target broker documentation: {error}"]
    apis = document["apis"]
    local_names = {node.name for node in ast.walk(tree) if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))}
    for node in ast.walk(tree):
        if version < (3, 6) and isinstance(node, (ast.JoinedStr, ast.AnnAssign)):
            errors.append(f"line {node.lineno}: f-strings and variable annotations require Python 3.6")
        if version < (3, 8) and isinstance(node, ast.NamedExpr):
            errors.append(f"line {node.lineno}: assignment expressions require Python 3.8")
        if version < (3, 6) and isinstance(node, ast.comprehension) and node.is_async:
            errors.append("async comprehensions require Python 3.6")
        if isinstance(node, ast.Import):
            modules = [alias.name.split(".")[0] for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            modules = [(node.module or "").split(".")[0]]
            if node.module == "__future__" and python_version == "3.5" and any(alias.name == "annotations" for alias in node.names):
                errors.append(f"line {node.lineno}: postponed annotations are unavailable in Python 3.5")
        else:
            modules = []
        for module in modules:
            if module in BLOCKED:
                errors.append(f"line {node.lineno}: forbidden strategy import: {module}")
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if node.name in apis and node.name not in CALLBACKS:
                errors.append(f"line {node.lineno}: strategy shadows platform API {node.name}")
            if node.name in CALLBACKS and node.name in apis:
                args = node.args
                declaration = ast.parse(apis[node.name]["signature"], mode="eval").body
                arity = len(declaration.args) + len(declaration.keywords)
                if isinstance(node, ast.AsyncFunctionDef) or len(args.args) != arity or args.vararg or args.kwarg or args.kwonlyargs or args.posonlyargs:
                    errors.append(f"line {node.lineno}: callback signature must match the target document: {node.name}")
        if not isinstance(node, ast.Call):
            continue
        name = node.func.id if isinstance(node.func, ast.Name) else None
        if name in UNSAFE_CALLS:
            errors.append(f"line {node.lineno}: dynamic execution/import is prohibited: {name}")
        if isinstance(node.func, ast.Subscript) and isinstance(node.func.value, ast.Call):
            owner = node.func.value.func
            if isinstance(owner, ast.Name) and owner.id == "globals":
                key = node.func.slice
                if isinstance(key, ast.Constant) and isinstance(key.value, str):
                    name = key.value
                else:
                    errors.append(f"line {node.lineno}: unresolved globals-based API dispatch; use documented direct calls")
        if name is None or (name in local_names and name not in apis):
            continue
        if name in apis:
            usage = apis[name].get("mode", "")
            if usage and {"research": "研究", "backtest": "回测", "trade": "交易"}[mode] not in usage:
                errors.append(f"line {node.lineno}: {name} is not documented for {mode}")
        elif name.startswith(("get_", "set_", "order", "cancel_order", "buy_open", "sell_open", "buy_close", "sell_close")):
            errors.append(f"line {node.lineno}: API is not listed in the {broker} original document: {name}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("strategy", type=Path)
    parser.add_argument("--broker", required=True, choices=["community", "guosheng", "dongguan", "shanxi"])
    parser.add_argument("--python-version", default="3.5")
    parser.add_argument("--mode", choices=["research", "backtest", "trade"], default="backtest")
    parser.add_argument("--docs-root", type=Path, default=find_docs_root())
    args = parser.parse_args()
    if args.docs_root is None:
        parser.error("cannot locate PtradeAPI documentation; pass --docs-root /path/to/ptradeAPI")
    errors = check(args.strategy.read_text(encoding="utf-8-sig"), args.broker, args.python_version, args.mode, args.docs_root)
    print(json.dumps({"passed": not errors, "errors": errors,
                      "scope": "Static checks only; review original parameter, callback, date and return contracts before platform execution."}, ensure_ascii=False, indent=2))
    raise SystemExit(1 if errors else 0)


if __name__ == "__main__":
    main()
