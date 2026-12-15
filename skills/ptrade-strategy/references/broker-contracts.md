# 四版本来源与需逐项核对的契约

文档根目录是包含 `docs/versions/api-inventory.json` 的 PtradeAPI 仓库。目录迁移或安装独立技能副本后，用 `--docs-root` 指定实际位置，不猜测网络地址。

| 券商键 | 存档版本 | 主文档 | 财务文档 |
|---|---|---|---|
| community | PBOXQT1.0V202202.00.005 | docs/original/Ptrade社区.md | 主文档及明确标注的可用来源 |
| guosheng | PBOXQT1.0V202202.01.016 | docs/original/Ptrade国盛.md | docs/original/Ptrade财务数据国盛.md |
| dongguan | PBOXQT1.0V202202.01.041 | docs/original/Ptrade东莞.md | docs/original/Ptrade财务数据东莞.md |
| shanxi | PBOXQT1.0V202202.03.000 | docs/original/Ptrade山西.md | docs/original/Ptrade财务数据山西.md |

`docs/versions/api-inventory.json` 提供签名、使用场景、原文路径和行号；`docs/versions/comparison.md` 提供导航。查看原文参数、返回、限制及示例后再确定行为。

## 不能被“统一优化”抹掉的差异

- `get_history/get_price`：股票字符串和单元素列表的返回规则不同。社区、山西 Python 3.11 的多股票返回是带 `code` 列的长表；国盛、东莞的单字段多股票表以股票为列，多字段为 Panel。原文另有 Python 3.5 形式，必须按实际策略环境核对。
- `get_history(is_dict)`：国盛签名没有该参数；`get_price(is_dict)`：国盛、东莞签名没有该参数。不能把本地扩展当作平台参数。
- `get_price`：原文说明不含当天；周/月/季/年按 `end_date + count` 查询。不要静默改变日期边界。
- `get_history`：签名写 `field='close'`，部分参数说明写默认多个字段。策略使用显式字段，保留原文冲突。
- `get_CCI`：二参数声明与四数组示例并存。三价格调用中的 `close` 必须保留，尤其是 `get_CCI(high, low, close=close, n=5)`；不能把它无条件改名为 `high`。
- 四份当前存档都把 `Order.status` 写为字符串，均列出 MACD/KDJ/RSI/CCI。历史更新记录不能推翻当前存档字段说明。
- 信用资产查询保留 `get_margin_assert`/山西 `get_margin_asset` 差异；国盛保留 `get_individual_transcation` 历史拼写。
- 社区、山西 `filter_stock_by_status` 的原文限定调用阶段；不能仅依据本地可调用性放宽阶段。
- 财务主文档与分表在位置参数、`date_type`、估值日期上存在冲突。分别核对显式日期、默认日期和发布日期，不统一猜测“当天”或“前一天”。

## 本地证据的边界

SimTradeLab 的同步成交模型不能证明真实平台的异步挂单行为；空列表占位、模拟账号和本地元数据近似也不能证明券商数据契约。交易文件手续费可以核对本地实际扣费，但券商费用规则仍需目标环境结果。

东莞在 2026-12-15 实际拒绝了含 `import sys`、`import os` 的验证策略。该失败只证明模块限制，未验证其他 API 行为。修改验证策略后必须再次运行；不得把旧失败日志视为新代码的运行结果。
