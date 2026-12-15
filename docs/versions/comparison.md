# 四版本 API 对照

对照社区 V005、国盛 V016、东莞 V041、山西 V03.000 的原文。以下结论不使用“版本越新越全”或“完全兼容”作为前提。

| 版本 | 完整版本号 | 原文 |
|---|---|---|
| 社区 V005 | PBOXQT1.0V202202.00.005 | [社区](../original/Ptrade社区.md) |
| 国盛 V016 | PBOXQT1.0V202202.01.016 | [国盛](../original/Ptrade国盛.md) |
| 东莞 V041 | PBOXQT1.0V202202.01.041 | [东莞](../original/Ptrade东莞.md) |
| 山西 V03.000 | PBOXQT1.0V202202.03.000 | [山西](../original/Ptrade山西.md) |

## 行情返回值

| 场景 | 社区 | 国盛 | 东莞 | 山西 |
|---|---|---|---|---|
| 股票字符串，单字段或多字段 | DataFrame，行情字段列 | 同左 | 同左 | 同左 |
| 股票列表，Python 3.11 | 带 `code` 列的长表 | 单字段为股票列，多字段为 Panel | 同国盛 | 带 `code` 列的长表 |
| `get_history(is_dict=True)` | 数组字典 | 原文没有此参数 | 数组字典 | 数组字典 |
| `get_price(is_dict=True)` | 数组字典 | 原文没有此参数 | 原文没有此参数 | 数组字典 |
| `unlimited` 字段 | 浮点 | 浮点 | 浮点 | 整数 |

单元素列表仍按多股票请求处理，不能与股票字符串混用。社区和山西原文另列出 Python 3.5 的旧返回形式，移植时要同时核对 Python 版本。

四份原文都列出分钟、日、周、月、季、年等周期；旧说明中“社区只有 1d/1m”的结论与原文不符。

## 工具和命名

| 项目 | 社区 | 国盛 | 东莞 | 山西 |
|---|---|---|---|---|
| MACD、KDJ、RSI、CCI | 均列出 | 均列出 | 均列出 | 均列出 |
| `get_frequency` | `daily/minute` | 未列出 | 未列出 | `daily/minute` |
| `get_business_type` | 小写业务类型 | 未列出 | 未列出 | 小写业务类型 |
| `create_dir` 返回 | None | None | None | bool |
| 信用资产查询 | `get_margin_assert` | `get_margin_assert` | `get_margin_assert` | `get_margin_asset` |
| 逐笔成交查询 | `get_individual_transaction` | `get_individual_transcation` | `get_individual_transaction` | `get_individual_transaction` |

四份原文的 Order 字段说明均使用字符串委托状态。旧版变更记录提到 int 到 str 的历史变化，不能据此把当前社区文档的状态认定为 int。

## 原文中需要保留的差异

- `get_history` 的签名写 `field='close'`，参数说明又写默认多个行情字段；不能忽略这个冲突。
- `get_price` 写明不包含当天数据，周/月/季/年周期只支持 `end_date + count`，不支持 `start_date + end_date`。
- `get_CCI` 同时出现 `get_CCI(close, n=14)` 声明和四数组调用示例，两个形式应分别核对。
- 社区、山西的 `filter_stock_by_status` 说明限定在 `before_trading_start` 调用。
- 财务主文档、分表文档的 `date_type`、位置参数和估值日期说明存在差异，详见 [财务版本说明](financial-data-comparison.md)。
- 期货与期权的同名 `buy_open/sell_close/sell_open/buy_close` 不能仅按函数名合并；名称索引保留同名签名变体。

## 迁移核对

先核对接口名称，再核对关键词参数、股票字符串/列表、返回字段类型、日期边界和调用阶段。某版本原文没有列出的扩展接口，需要在实际券商环境中另行确认。

[按 API 检索](../api-index.md) · [文档入口](../README.md)
