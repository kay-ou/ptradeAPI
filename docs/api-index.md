# 按 API 名称检索

先选择券商版本，再查看该版本的签名与原文。`—` 表示该份原文未列出接口，不等同于对其他部署环境作判断。

[文档入口](README.md) · [版本对照](versions/comparison.md) · [按功能查找](api-reference/README.md)

## 快速定位

- [after_trading_cancel_order](#after_trading_cancel_order)
- [after_trading_end](#after_trading_end)
- [after_trading_order](#after_trading_order)
- [before_trading_start](#before_trading_start)
- [buy_close](#buy_close)
- [buy_open](#buy_open)
- [cancel_order](#cancel_order)
- [cancel_order_ex](#cancel_order_ex)
- [check_limit](#check_limit)
- [check_strategy](#check_strategy)
- [close_prepared](#close_prepared)
- [convert_position_from_csv](#convert_position_from_csv)
- [create_dir](#create_dir)
- [debt_to_stock_order](#debt_to_stock_order)
- [etf_basket_order](#etf_basket_order)
- [etf_purchase_redemption](#etf_purchase_redemption)
- [filter_stock_by_status](#filter_stock_by_status)
- [fund_transfer](#fund_transfer)
- [get_Ashares](#get_ashares)
- [get_CCI](#get_cci)
- [get_KDJ](#get_kdj)
- [get_MACD](#get_macd)
- [get_RSI](#get_rsi)
- [get_all_orders](#get_all_orders)
- [get_all_positions](#get_all_positions)
- [get_all_trades_days](#get_all_trades_days)
- [get_assure_security_list](#get_assure_security_list)
- [get_business_type](#get_business_type)
- [get_cb_info](#get_cb_info)
- [get_cb_list](#get_cb_list)
- [get_contract_info](#get_contract_info)
- [get_covered_lock_amount](#get_covered_lock_amount)
- [get_covered_unlock_amount](#get_covered_unlock_amount)
- [get_crdt_fund](#get_crdt_fund)
- [get_current_kline_count](#get_current_kline_count)
- [get_deliver](#get_deliver)
- [get_dominant_contract](#get_dominant_contract)
- [get_enslo_security_info](#get_enslo_security_info)
- [get_etf_info](#get_etf_info)
- [get_etf_list](#get_etf_list)
- [get_etf_stock_info](#get_etf_stock_info)
- [get_etf_stock_list](#get_etf_stock_list)
- [get_frequency](#get_frequency)
- [get_fundamentals](#get_fundamentals)
- [get_fundjour](#get_fundjour)
- [get_gear_price](#get_gear_price)
- [get_history](#get_history)
- [get_index_stocks](#get_index_stocks)
- [get_individual_entrust](#get_individual_entrust)
- [get_individual_transaction](#get_individual_transaction)
- [get_individual_transcation](#get_individual_transcation)
- [get_industry_stocks](#get_industry_stocks)
- [get_instruments](#get_instruments)
- [get_ipo_stocks](#get_ipo_stocks)
- [get_lucky_info](#get_lucky_info)
- [get_margin_assert](#get_margin_assert)
- [get_margin_asset](#get_margin_asset)
- [get_margin_contract](#get_margin_contract)
- [get_margin_contractreal](#get_margin_contractreal)
- [get_margin_entrans_amount](#get_margin_entrans_amount)
- [get_margin_rate](#get_margin_rate)
- [get_margincash_close_amount](#get_margincash_close_amount)
- [get_margincash_open_amount](#get_margincash_open_amount)
- [get_margincash_stocks](#get_margincash_stocks)
- [get_marginsec_close_amount](#get_marginsec_close_amount)
- [get_marginsec_open_amount](#get_marginsec_open_amount)
- [get_marginsec_stocks](#get_marginsec_stocks)
- [get_market_detail](#get_market_detail)
- [get_market_list](#get_market_list)
- [get_open_orders](#get_open_orders)
- [get_opt_contracts](#get_opt_contracts)
- [get_opt_last_dates](#get_opt_last_dates)
- [get_opt_objects](#get_opt_objects)
- [get_order](#get_order)
- [get_orders](#get_orders)
- [get_position](#get_position)
- [get_positions](#get_positions)
- [get_price](#get_price)
- [get_reits_list](#get_reits_list)
- [get_research_path](#get_research_path)
- [get_snapshot](#get_snapshot)
- [get_sort_msg](#get_sort_msg)
- [get_stock_blocks](#get_stock_blocks)
- [get_stock_exrights](#get_stock_exrights)
- [get_stock_info](#get_stock_info)
- [get_stock_name](#get_stock_name)
- [get_stock_status](#get_stock_status)
- [get_tick_direction](#get_tick_direction)
- [get_trade_days](#get_trade_days)
- [get_trade_name](#get_trade_name)
- [get_trades](#get_trades)
- [get_trades_file](#get_trades_file)
- [get_trading_day](#get_trading_day)
- [get_trading_day_by_date](#get_trading_day_by_date)
- [get_trend_data](#get_trend_data)
- [get_underlying_code](#get_underlying_code)
- [get_user_name](#get_user_name)
- [handle_data](#handle_data)
- [initialize](#initialize)
- [ipo_stocks_order](#ipo_stocks_order)
- [is_trade](#is_trade)
- [log](#log)
- [margin_trade](#margin_trade)
- [margincash_close](#margincash_close)
- [margincash_direct_refund](#margincash_direct_refund)
- [margincash_open](#margincash_open)
- [marginsec_close](#marginsec_close)
- [marginsec_direct_refund](#marginsec_direct_refund)
- [marginsec_open](#marginsec_open)
- [market_fund_transfer](#market_fund_transfer)
- [on_order_response](#on_order_response)
- [on_trade_response](#on_trade_response)
- [open_prepared](#open_prepared)
- [option_covered_lock](#option_covered_lock)
- [option_covered_unlock](#option_covered_unlock)
- [option_exercise](#option_exercise)
- [order](#order)
- [order_market](#order_market)
- [order_target](#order_target)
- [order_target_value](#order_target_value)
- [order_tick](#order_tick)
- [order_value](#order_value)
- [permission_test](#permission_test)
- [run_daily](#run_daily)
- [run_interval](#run_interval)
- [sell_close](#sell_close)
- [sell_open](#sell_open)
- [send_email](#send_email)
- [send_qywx](#send_qywx)
- [set_benchmark](#set_benchmark)
- [set_commission](#set_commission)
- [set_email_info](#set_email_info)
- [set_fixed_slippage](#set_fixed_slippage)
- [set_future_commission](#set_future_commission)
- [set_limit_mode](#set_limit_mode)
- [set_margin_rate](#set_margin_rate)
- [set_parameters](#set_parameters)
- [set_slippage](#set_slippage)
- [set_universe](#set_universe)
- [set_volume_ratio](#set_volume_ratio)
- [set_yesterday_position](#set_yesterday_position)
- [tick_data](#tick_data)

## after_trading_cancel_order

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `after_trading_cancel_order(order_param)` | [原文](original/Ptrade社区.md#after_trading_cancel_order---盘后固定价委托撤单股票) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `after_trading_cancel_order(order_param)` | [原文](original/Ptrade国盛.md#after_trading_cancel_order---盘后固定价委托撤单股票) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `after_trading_cancel_order(order_param)` | [原文](original/Ptrade东莞.md#after_trading_cancel_order---盘后固定价委托撤单股票) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用、仅在股票交易模块可用，对接ATP柜台不支持该函数 | `after_trading_cancel_order(order_param)` | [原文](original/Ptrade山西.md#after_trading_cancel_order---盘后固定价委托撤单股票) |

## after_trading_end

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `after_trading_end(context, data)` | [原文](original/Ptrade社区.md#after_trading_end可选) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `after_trading_end(context, data)` | [原文](original/Ptrade国盛.md#after_trading_end可选) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `after_trading_end(context, data)` | [原文](original/Ptrade东莞.md#after_trading_end可选) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `after_trading_end(context, data)` | [原文](original/Ptrade山西.md#after_trading_end可选) |

## after_trading_order

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `after_trading_order(security, amount, entrust_price)` | [原文](original/Ptrade社区.md#after_trading_order---盘后固定价委托股票) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `after_trading_order(security, amount, entrust_price)` | [原文](original/Ptrade国盛.md#after_trading_order---盘后固定价委托股票) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `after_trading_order(security, amount, entrust_price)` | [原文](original/Ptrade东莞.md#after_trading_order---盘后固定价委托股票) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用、仅在股票交易模块可用，对接ATP柜台不支持该函数 | `after_trading_order(security, amount, entrust_price)` | [原文](original/Ptrade山西.md#after_trading_order---盘后固定价委托股票) |

## before_trading_start

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `before_trading_start(context, data)` | [原文](original/Ptrade社区.md#before_trading_start可选) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `before_trading_start(context, data)` | [原文](original/Ptrade国盛.md#before_trading_start可选) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `before_trading_start(context, data)` | [原文](original/Ptrade东莞.md#before_trading_start可选) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `before_trading_start(context, data)` | [原文](original/Ptrade山西.md#before_trading_start可选) |

## buy_close

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `buy_close(contract, amount, limit_price=None, close_today=False)` | [原文](original/Ptrade社区.md#buy_close---空平) |
| 国盛 V016 | 该函数仅在交易模块可用 | `buy_close(contract, amount, limit_price=None)` | [原文](original/Ptrade国盛.md#buy_close---义务仓平仓) |
| 国盛 V016 同名变体 | 该函数仅在回测、交易模块可用 | `buy_close(contract, amount, limit_price=None, close_today=False)` | [原文](original/Ptrade国盛.md#buy_close---空平) |
| 东莞 V041 | 该函数仅在交易模块可用 | `buy_close(contract, amount, limit_price=None)` | [原文](original/Ptrade东莞.md#buy_close---义务仓平仓) |
| 东莞 V041 同名变体 | 该函数仅在回测、交易模块可用 | `buy_close(contract, amount, limit_price=None, close_today=False)` | [原文](original/Ptrade东莞.md#buy_close---空平) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `buy_close(contract, amount, limit_price=None, close_today=False)` | [原文](original/Ptrade山西.md#buy_close---空平) |

## buy_open

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `buy_open(contract, amount, limit_price=None)` | [原文](original/Ptrade社区.md#buy_open---多开) |
| 国盛 V016 | 该函数仅在交易模块可用 | `buy_open(contract, amount, limit_price=None)` | [原文](original/Ptrade国盛.md#buy_open---权利仓开仓) |
| 国盛 V016 同名变体 | 该函数仅在回测、交易模块可用 | `buy_open(contract, amount, limit_price=None)` | [原文](original/Ptrade国盛.md#buy_open---多开) |
| 东莞 V041 | 该函数仅在交易模块可用 | `buy_open(contract, amount, limit_price=None)` | [原文](original/Ptrade东莞.md#buy_open---权利仓开仓) |
| 东莞 V041 同名变体 | 该函数仅在回测、交易模块可用 | `buy_open(contract, amount, limit_price=None)` | [原文](original/Ptrade东莞.md#buy_open---多开) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `buy_open(contract, amount, limit_price=None)` | [原文](original/Ptrade山西.md#buy_open---多开) |

## cancel_order

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `cancel_order(order_param)` | [原文](original/Ptrade社区.md#cancel_order---撤单) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `cancel_order(order_param)` | [原文](original/Ptrade国盛.md#cancel_order---撤单) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `cancel_order(order_param)` | [原文](original/Ptrade东莞.md#cancel_order---撤单) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `cancel_order(order_param)` | [原文](original/Ptrade山西.md#cancel_order---撤单) |

## cancel_order_ex

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块可用 | `cancel_order_ex(order_param)` | [原文](original/Ptrade社区.md#cancel_order_ex---撤单) |
| 国盛 V016 | 该函数仅在交易模块可用 | `cancel_order_ex(order_param)` | [原文](original/Ptrade国盛.md#cancel_order_ex---撤单) |
| 东莞 V041 | 该函数仅在交易模块可用 | `cancel_order_ex(order_param)` | [原文](original/Ptrade东莞.md#cancel_order_ex---撤单) |
| 山西 V03.000 | 该函数仅在交易模块可用 | `cancel_order_ex(order_param)` | [原文](original/Ptrade山西.md#cancel_order_ex---撤单) |

## check_limit

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块可用。 | `check_limit(security)` | [原文](original/Ptrade社区.md#check_limit---代码涨跌停状态判断) |
| 国盛 V016 | 该函数仅在交易模块可用。 | `check_limit(security)` | [原文](original/Ptrade国盛.md#check_limit---代码涨跌停状态判断) |
| 东莞 V041 | 该函数在研究、回测、交易模块可用。 | `check_limit(security, query_date=None)` | [原文](original/Ptrade东莞.md#check_limit---代码涨跌停状态判断) |
| 山西 V03.000 | 该函数在研究、回测、交易模块可用。 | `check_limit(security, query_date=None)` | [原文](original/Ptrade山西.md#check_limit---代码涨跌停状态判断) |

## check_strategy

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在研究模块可用 | `check_strategy(strategy_content=None, strategy_path=None)` | [原文](original/Ptrade社区.md#check_strategy-检查策略内容) |
| 国盛 V016 | — | — | — |
| 东莞 V041 | — | — | — |
| 山西 V03.000 | 该函数在研究模块可用 | `check_strategy(strategy_content=None, strategy_path=None)` | [原文](original/Ptrade山西.md#check_strategy-检查策略内容) |

## close_prepared

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | — | — | — |
| 国盛 V016 | 该函数仅在交易模块可用 | `close_prepared(contract, amount, limit_price=None)` | [原文](original/Ptrade国盛.md#close_prepared---备兑平仓) |
| 东莞 V041 | 该函数仅在交易模块可用 | `close_prepared(contract, amount, limit_price=None)` | [原文](original/Ptrade东莞.md#close_prepared---备兑平仓) |
| 山西 V03.000 | — | — | — |

## convert_position_from_csv

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测模块可用 | `convert_position_from_csv(path)` | [原文](original/Ptrade社区.md#convert_position_from_csv--获取设置底仓的参数列表股票) |
| 国盛 V016 | 该函数仅在回测模块可用 | `convert_position_from_csv(path)` | [原文](original/Ptrade国盛.md#convert_position_from_csv--获取设置底仓的参数列表股票) |
| 东莞 V041 | 该函数仅在回测模块可用 | `convert_position_from_csv(path)` | [原文](original/Ptrade东莞.md#convert_position_from_csv--获取设置底仓的参数列表股票) |
| 山西 V03.000 | 该函数仅在回测模块可用 | `convert_position_from_csv(path)` | [原文](original/Ptrade山西.md#convert_position_from_csv---获取设置底仓的参数列表股票) |

## create_dir

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在研究、回测、交易模块可用 | `create_dir(user_path=None)` | [原文](original/Ptrade社区.md#create_dir-创建文件目录路径) |
| 国盛 V016 | 该函数在研究、回测、交易模块可用 | `create_dir(user_path=None)` | [原文](original/Ptrade国盛.md#create_dir-创建文件目录路径) |
| 东莞 V041 | 该函数在研究、回测、交易模块可用 | `create_dir(user_path=None)` | [原文](original/Ptrade东莞.md#create_dir-创建文件目录路径) |
| 山西 V03.000 | 该函数在研究、回测、交易模块可用 | `create_dir(user_path)` | [原文](original/Ptrade山西.md#create_dir-创建文件路径) |

## debt_to_stock_order

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块可用 | `debt_to_stock_order(security, amount)` | [原文](original/Ptrade社区.md#debt_to_stock_order---债转股委托) |
| 国盛 V016 | 该函数仅在交易模块可用 | `debt_to_stock_order(security, amount)` | [原文](original/Ptrade国盛.md#debt_to_stock_order---债转股委托) |
| 东莞 V041 | 该函数仅在交易模块可用 | `debt_to_stock_order(security, amount)` | [原文](original/Ptrade东莞.md#debt_to_stock_order---债转股委托) |
| 山西 V03.000 | 该函数仅在交易模块可用 | `debt_to_stock_order(security, amount)` | [原文](original/Ptrade山西.md#debt_to_stock_order---债转股委托) |

## etf_basket_order

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `etf_basket_order(etf_code ,amount, price_style=None, position=True, info=None)` | [原文](original/Ptrade社区.md#etf_basket_order---etf成分券篮子下单) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `etf_basket_order(etf_code ,amount, price_style=None, position=True, info=None)` | [原文](original/Ptrade国盛.md#etf_basket_order---etf成分券篮子下单) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `etf_basket_order(etf_code ,amount, price_style=None, position=True, info=None)` | [原文](original/Ptrade东莞.md#etf_basket_order---etf成分券篮子下单) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用、仅在股票交易模块可用，对接jz_ufx、ATP、云订柜台不支持该函数 | `etf_basket_order(etf_code ,amount, price_style=None, position=True, info=None)` | [原文](original/Ptrade山西.md#etf_basket_order---etf成分券篮子下单) |

## etf_purchase_redemption

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `etf_purchase_redemption(etf_code,amount,limit_price=None)` | [原文](original/Ptrade社区.md#etf_purchase_redemption---etf基金申赎接口) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `etf_purchase_redemption(etf_code,amount,limit_price=None)` | [原文](original/Ptrade国盛.md#etf_purchase_redemption---etf基金申赎接口) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `etf_purchase_redemption(etf_code,amount,limit_price=None)` | [原文](original/Ptrade东莞.md#etf_purchase_redemption---etf基金申赎接口) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用、仅在股票交易模块可用，对接jz_ufx、ATP、云订柜台不支持该函数 | `etf_purchase_redemption(etf_code,amount,limit_price=None)` | [原文](original/Ptrade山西.md#etf_purchase_redemption---etf基金申赎接口) |

## filter_stock_by_status

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在回测、交易、研究模块可用 | `filter_stock_by_status(stocks, filter_type=["ST", "HALT", "DELISTING"], query_date=None)` | [原文](original/Ptrade社区.md#filter_stock_by_status-过滤指定状态的股票代码) |
| 国盛 V016 | — | — | — |
| 东莞 V041 | — | — | — |
| 山西 V03.000 | 该函数在回测、交易、研究模块可用 | `filter_stock_by_status(stocks, filter_type=["ST","HALT","DELISTING"], query_date=None)` | [原文](original/Ptrade山西.md#filter_stock_by_status-过滤指定状态的股票代码) |

## fund_transfer

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在股票交易模块可用 | `fund_transfer(trans_direction, occur_balance, exchange_type="1")` | [原文](original/Ptrade社区.md#fund_transfer-资金调拨) |
| 国盛 V016 | — | — | — |
| 东莞 V041 | — | — | — |
| 山西 V03.000 | 该函数仅在股票交易模块可用 | `fund_transfer(trans_direction, occur_balance, exchange_type="1")` | [原文](original/Ptrade山西.md#fund_transfer-资金调拨) |

## get_Ashares

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在研究、回测、交易模块可用 | `get_Ashares(date=None)` | [原文](original/Ptrade社区.md#get_ashares--获取指定日期a股代码列表) |
| 国盛 V016 | 该函数在研究、回测、交易模块可用 | `get_Ashares(date=None)` | [原文](original/Ptrade国盛.md#get_ashares--获取指定日期a股代码列表) |
| 东莞 V041 | 该函数在研究、回测、交易模块可用 | `get_Ashares(date=None)` | [原文](original/Ptrade东莞.md#get_ashares--获取指定日期a股代码列表) |
| 山西 V03.000 | 该函数在研究、回测、交易模块可用 | `get_Ashares(date=None)` | [原文](original/Ptrade山西.md#get_ashares---获取指定日期a股代码列表) |

## get_CCI

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `get_CCI(close, n=14)` | [原文](original/Ptrade社区.md#get_cci---顺势指标) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `get_CCI(close, n=14)` | [原文](original/Ptrade国盛.md#get_cci---顺势指标) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `get_CCI(close, n=14)` | [原文](original/Ptrade东莞.md#get_cci---顺势指标) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `get_CCI(close, n=14)` | [原文](original/Ptrade山西.md#get_cci---顺势指标) |

## get_KDJ

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `get_KDJ(high, low, close, n=9, m1=3, m2=3)` | [原文](original/Ptrade社区.md#get_kdj---随机指标) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `get_KDJ(high, low, close, n=9, m1=3, m2=3)` | [原文](original/Ptrade国盛.md#get_kdj---随机指标) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `get_KDJ(high, low, close, n=9, m1=3, m2=3)` | [原文](original/Ptrade东莞.md#get_kdj---随机指标) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `get_KDJ(high, low, close, n=9, m1=3, m2=3)` | [原文](original/Ptrade山西.md#get_kdj---随机指标) |

## get_MACD

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `get_MACD(close, short=12, long=26, m=9)` | [原文](original/Ptrade社区.md#get_macd---异同移动平均线) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `get_MACD(close, short=12, long=26, m=9)` | [原文](original/Ptrade国盛.md#get_macd---异同移动平均线) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `get_MACD(close, short=12, long=26, m=9)` | [原文](original/Ptrade东莞.md#get_macd---异同移动平均线) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `get_MACD(close, short=12, long=26, m=9)` | [原文](original/Ptrade山西.md#get_macd---异同移动平均线) |

## get_RSI

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `get_RSI(close, n=6)` | [原文](original/Ptrade社区.md#get_rsi---相对强弱指标) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `get_RSI(close, n=6)` | [原文](original/Ptrade国盛.md#get_rsi---相对强弱指标) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `get_RSI(close, n=6)` | [原文](original/Ptrade东莞.md#get_rsi---相对强弱指标) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `get_RSI(close, n=6)` | [原文](original/Ptrade山西.md#get_rsi---相对强弱指标) |

## get_all_orders

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块可用 | `get_all_orders(security=None)` | [原文](original/Ptrade社区.md#get_all_orders---获取账户当日全部订单) |
| 国盛 V016 | 该函数仅在交易模块可用 | `get_all_orders(security=None)` | [原文](original/Ptrade国盛.md#get_all_orders---获取账户当日全部订单) |
| 东莞 V041 | 该函数仅在交易模块可用 | `get_all_orders(security=None)` | [原文](original/Ptrade东莞.md#get_all_orders---获取账户当日全部订单) |
| 山西 V03.000 | 该函数仅在交易模块可用 | `get_all_orders(security=None)` | [原文](original/Ptrade山西.md#get_all_orders---获取账户当日全部订单) |

## get_all_positions

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | — | — | — |
| 国盛 V016 | — | — | — |
| 东莞 V041 | — | — | — |
| 山西 V03.000 | 该函数仅在交易模块可用 | `get_all_positions()` | [原文](original/Ptrade山西.md#get_all_positions---获取全部持仓信息) |

## get_all_trades_days

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在研究、回测、交易模块可用 | `get_all_trades_days(date=None)` | [原文](original/Ptrade社区.md#get_all_trades_days---获取全部交易日期) |
| 国盛 V016 | 该函数在研究、回测、交易模块可用 | `get_all_trades_days(date=None)` | [原文](original/Ptrade国盛.md#get_all_trades_days---获取全部交易日期) |
| 东莞 V041 | 该函数在研究、回测、交易模块可用 | `get_all_trades_days(date=None)` | [原文](original/Ptrade东莞.md#get_all_trades_days---获取全部交易日期) |
| 山西 V03.000 | 该函数在研究、回测、交易模块可用 | `get_all_trades_days(date=None)` | [原文](original/Ptrade山西.md#get_all_trades_days---获取全部交易日期) |

## get_assure_security_list

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_assure_security_list()` | [原文](original/Ptrade社区.md#get_assure_security_list---担保券查询) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_assure_security_list()` | [原文](original/Ptrade国盛.md#get_assure_security_list---担保券查询) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_assure_security_list()` | [原文](original/Ptrade东莞.md#get_assure_security_list---担保券查询) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用，对接顶点HTS柜台暂不支持该函数。 | `get_assure_security_list()` | [原文](original/Ptrade山西.md#get_assure_security_list---担保券查询) |

## get_business_type

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在回测、交易模块可用 | `get_business_type()` | [原文](original/Ptrade社区.md#get_business_type---获取当前策略的业务类型) |
| 国盛 V016 | — | — | — |
| 东莞 V041 | — | — | — |
| 山西 V03.000 | 该函数在回测、交易模块可用 | `get_business_type()` | [原文](original/Ptrade山西.md#get_business_type---获取当前策略的业务类型) |

## get_cb_info

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在研究、交易模块可用 | `get_cb_info()` | [原文](original/Ptrade社区.md#get_cb_info---获取可转债基础信息) |
| 国盛 V016 | — | — | — |
| 东莞 V041 | 该函数仅在研究、交易模块可用 | `get_cb_info()` | [原文](original/Ptrade东莞.md#get_cb_info--获取可转债基础信息) |
| 山西 V03.000 | 该函数仅在研究、交易模块可用 | `get_cb_info()` | [原文](original/Ptrade山西.md#get_cb_info---获取可转债基础信息) |

## get_cb_list

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块可用 | `get_cb_list()` | [原文](original/Ptrade社区.md#get_cb_list-获取可转债市场代码表) |
| 国盛 V016 | 该函数仅在交易模块可用 | `get_cb_list()` | [原文](original/Ptrade国盛.md#get_cb_list-获取可转债市场代码表) |
| 东莞 V041 | 该函数仅在交易模块可用 | `get_cb_list()` | [原文](original/Ptrade东莞.md#get_cb_list-获取可转债市场代码表) |
| 山西 V03.000 | 该函数仅在交易模块可用 | `get_cb_list()` | [原文](original/Ptrade山西.md#get_cb_list-获取可转债市场代码表) |

## get_contract_info

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | — | — | — |
| 国盛 V016 | 该函数在研究、回测、交易模块可用 | `get_contract_info(contract)` | [原文](original/Ptrade国盛.md#get_contract_info---获取期权合约信息) |
| 东莞 V041 | 该函数在研究、回测、交易模块可用 | `get_contract_info(contract)` | [原文](original/Ptrade东莞.md#get_contract_info---获取期权合约信息) |
| 山西 V03.000 | — | — | — |

## get_covered_lock_amount

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | — | — | — |
| 国盛 V016 | 该函数仅在交易模块可用 | `get_covered_lock_amount(code)` | [原文](original/Ptrade国盛.md#get_covered_lock_amount---获取期权标的允许备兑锁定数量) |
| 东莞 V041 | 该函数仅在交易模块可用 | `get_covered_lock_amount(code)` | [原文](original/Ptrade东莞.md#get_covered_lock_amount---获取期权标的允许备兑锁定数量) |
| 山西 V03.000 | — | — | — |

## get_covered_unlock_amount

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | — | — | — |
| 国盛 V016 | 该函数仅在交易模块可用 | `get_covered_unlock_amount(code)` | [原文](original/Ptrade国盛.md#get_covered_unlock_amount---获取期权标的允许备兑解锁数量) |
| 东莞 V041 | 该函数仅在交易模块可用 | `get_covered_unlock_amount(code)` | [原文](original/Ptrade东莞.md#get_covered_unlock_amount---获取期权标的允许备兑解锁数量) |
| 山西 V03.000 | — | — | — |

## get_crdt_fund

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用。 | `get_crdt_fund(cash_group=None)` | [原文](original/Ptrade社区.md#get_crdt_fund---可融资金信息查询) |
| 国盛 V016 | — | — | — |
| 东莞 V041 | — | — | — |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用。 | `get_crdt_fund(cash_group=None)` | [原文](original/Ptrade山西.md#get_crdt_fund---可融资金信息查询) |

## get_current_kline_count

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在回测、交易、研究模块可用 | `get_current_kline_count()` | [原文](original/Ptrade社区.md#get_current_kline_count-获取股票业务当前时间的分钟bar数量) |
| 国盛 V016 | — | — | — |
| 东莞 V041 | — | — | — |
| 山西 V03.000 | 该函数在回测、交易、研究模块可用 | `get_current_kline_count()` | [原文](original/Ptrade山西.md#get_current_kline_count-获取股票业务当前时间的分钟bar数量) |

## get_deliver

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块使用；仅支持before_trading_start和after_trading_end阶段调用 | `get_deliver(start_date, end_date)` | [原文](original/Ptrade社区.md#get_deliver--获取历史交割单信息) |
| 国盛 V016 | 该函数仅在交易模块使用；仅支持before_trading_start和after_trading_end阶段调用 | `get_deliver(start_date, end_date)` | [原文](original/Ptrade国盛.md#get_deliver--获取历史交割单信息) |
| 东莞 V041 | 该函数仅在交易模块使用；仅支持before_trading_start和after_trading_end阶段调用 | `get_deliver(start_date, end_date)` | [原文](original/Ptrade东莞.md#get_deliver--获取历史交割单信息) |
| 山西 V03.000 | 该函数仅在交易模块使用；仅支持before_trading_start和after_trading_end阶段调用，对接ATP柜台不支持该函数 | `get_deliver(start_date, end_date)` | [原文](original/Ptrade山西.md#get_deliver---获取历史交割单信息) |

## get_dominant_contract

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | — | — | — |
| 国盛 V016 | — | — | — |
| 东莞 V041 | — | — | — |
| 山西 V03.000 | 该函数在研究、回测、交易模块可用 | `get_dominant_contract(contract, date=None)` | [原文](original/Ptrade山西.md#get_dominant_contract--获取主力合约代码) |

## get_enslo_security_info

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用。 | `get_enslo_security_info(cash_group=None)` | [原文](original/Ptrade社区.md#get_enslo_security_info---融券信息查询) |
| 国盛 V016 | — | — | — |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_enslo_security_info()` | [原文](original/Ptrade东莞.md#get_enslo_security_info---融券头寸信息查询) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用。 | `get_enslo_security_info(cash_group=None)` | [原文](original/Ptrade山西.md#get_enslo_security_info---融券信息查询) |

## get_etf_info

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `get_etf_info(etf_code)` | [原文](original/Ptrade社区.md#get_etf_info---获取etf信息) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `get_etf_info(etf_code)` | [原文](original/Ptrade国盛.md#get_etf_info---获取etf信息) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `get_etf_info(etf_code)` | [原文](original/Ptrade东莞.md#get_etf_info---获取etf信息) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用、仅在股票交易模块可用，对接jz_ufx、ATP、云订柜台不支持该函数 | `get_etf_info(etf_code)` | [原文](original/Ptrade山西.md#get_etf_info---获取etf信息) |

## get_etf_list

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `get_etf_list()` | [原文](original/Ptrade社区.md#get_etf_list---获取etf代码) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `get_etf_list()` | [原文](original/Ptrade国盛.md#get_etf_list---获取etf代码) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `get_etf_list()` | [原文](original/Ptrade东莞.md#get_etf_list---获取etf代码) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用、仅在股票交易模块可用，对接jz_ufx、ATP、云订柜台不支持该函数 | `get_etf_list()` | [原文](original/Ptrade山西.md#get_etf_list---获取etf代码) |

## get_etf_stock_info

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `get_etf_stock_info(etf_code,security)` | [原文](original/Ptrade社区.md#get_etf_stock_info---获取etf成分券信息) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `get_etf_stock_info(etf_code,security)` | [原文](original/Ptrade国盛.md#get_etf_stock_info---获取etf成分券信息) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `get_etf_stock_info(etf_code,security)` | [原文](original/Ptrade东莞.md#get_etf_stock_info---获取etf成分券信息) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用、仅在股票交易模块可用，对接jz_ufx、ATP、云订柜台不支持该函数 | `get_etf_stock_info(etf_code,security)` | [原文](original/Ptrade山西.md#get_etf_stock_info---获取etf成分券信息) |

## get_etf_stock_list

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `get_etf_stock_list(etf_code)` | [原文](original/Ptrade社区.md#get_etf_stock_list---获取etf成分券列表) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `get_etf_stock_list(etf_code)` | [原文](original/Ptrade国盛.md#get_etf_stock_list---获取etf成分券列表) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `get_etf_stock_list(etf_code)` | [原文](original/Ptrade东莞.md#get_etf_stock_list---获取etf成分券列表) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用、仅在股票交易模块可用，对接jz_ufx、ATP、云订柜台不支持该函数 | `get_etf_stock_list(etf_code)` | [原文](original/Ptrade山西.md#get_etf_stock_list---获取etf成分券列表) |

## get_frequency

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在回测、交易模块可用 | `get_frequency()` | [原文](original/Ptrade社区.md#get_frequency-获取当前业务代码的周期) |
| 国盛 V016 | — | — | — |
| 东莞 V041 | — | — | — |
| 山西 V03.000 | 该函数在回测、交易模块可用 | `get_frequency()` | [原文](original/Ptrade山西.md#get_frequency-获取当前业务代码的周期) |

## get_fundamentals

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数可在研究、回测、交易模块使用 | `get_fundamentals(security, table, fields = None, date = None, start_year = None, end_year = None, report_types = None, date_type = None, merge_type = None)` | [原文](original/Ptrade社区.md#get_fundamentals-获取财务数据) |
| 国盛 V016 | 该函数可在研究、回测、交易模块使用 | `get_fundamentals(security, table, fields = None, date = None, start_year = None, end_year = None, report_types = None, date_type = None, merge_type = None)` | [原文](original/Ptrade国盛.md#get_fundamentals-获取财务数据) |
| 东莞 V041 | 该函数可在研究、回测、交易模块使用 | `get_fundamentals(security, table, fields=None, date=None, start_year=None, end_year=None, report_types=None, merge_type=None)` | [原文](original/Ptrade东莞.md#get_fundamentals-获取财务数据) |
| 山西 V03.000 | 该函数可在研究、回测、交易模块使用 | `get_fundamentals(security, table, fields =None, date =None, start_year =None, end_year =None, report_types =None, merge_type =None, is_dataframe =False)` | [原文](original/Ptrade山西.md#get_fundamentals-获取财务数据) |

## get_fundjour

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块使用；仅支持before_trading_start和after_trading_end阶段调用 | `get_fundjour(start_date, end_date)` | [原文](original/Ptrade社区.md#get_fundjour--获取历史资金流水信息) |
| 国盛 V016 | 该函数仅在交易模块使用；仅支持before_trading_start和after_trading_end阶段调用 | `get_fundjour(start_date, end_date)` | [原文](original/Ptrade国盛.md#get_fundjour--获取历史资金流水信息) |
| 东莞 V041 | 该函数仅在交易模块使用；仅支持before_trading_start和after_trading_end阶段调用 | `get_fundjour(start_date, end_date)` | [原文](original/Ptrade东莞.md#get_fundjour--获取历史资金流水信息) |
| 山西 V03.000 | 该函数仅在交易模块使用；仅支持before_trading_start和after_trading_end阶段调用，对接jz_ufx、ATP、云订柜台不支持该函数 | `get_fundjour(start_date, end_date)` | [原文](original/Ptrade山西.md#get_fundjour---获取历史资金流水信息) |

## get_gear_price

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块可用 | `get_gear_price(sids)` | [原文](original/Ptrade社区.md#get_gear_price--获取指定代码的档位行情价格) |
| 国盛 V016 | 该函数仅在交易模块可用 | `get_gear_price(sids)` | [原文](original/Ptrade国盛.md#get_gear_price--获取指定代码的档位行情价格) |
| 东莞 V041 | 该函数仅在交易模块可用 | `get_gear_price(sids)` | [原文](original/Ptrade东莞.md#get_gear_price--获取指定代码的档位行情价格) |
| 山西 V03.000 | 该函数仅在交易模块可用 | `get_gear_price(sids)` | [原文](original/Ptrade山西.md#get_gear_price---获取指定代码的档位行情价格) |

## get_history

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易、研究模块可用 | `get_history(count, frequency='1d', field='close', security_list=None, fq=None, include=False, fill='nan', is_dict=False)` | [原文](original/Ptrade社区.md#get_history---获取历史行情) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `get_history(count, frequency='1d', field='close', security_list=None, fq=None, include=False, fill='nan')` | [原文](original/Ptrade国盛.md#get_history---获取历史行情) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `get_history(count, frequency='1d', field='close', security_list=None, fq=None, include=False, fill='nan', is_dict=False)` | [原文](original/Ptrade东莞.md#get_history---获取历史行情) |
| 山西 V03.000 | 该函数仅在回测、交易、研究模块可用 | `get_history(count, frequency='1d', field='close', security_list=None, fq=None, include=False, fill='nan', is_dict=False)` | [原文](original/Ptrade山西.md#get_history---获取历史行情) |

## get_index_stocks

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在研究、回测、交易模块可用 | `get_index_stocks(index_code,date)` | [原文](original/Ptrade社区.md#get_index_stocks--获取指数成分股) |
| 国盛 V016 | 该函数在研究、回测、交易模块可用 | `get_index_stocks(index_code,date)` | [原文](original/Ptrade国盛.md#get_index_stocks--获取指数成分股) |
| 东莞 V041 | 该函数在研究、回测、交易模块可用 | `get_index_stocks(index_code,date)` | [原文](original/Ptrade东莞.md#get_index_stocks--获取指数成分股) |
| 山西 V03.000 | 该函数在研究、回测、交易模块可用 | `get_index_stocks(index_code,date)` | [原文](original/Ptrade山西.md#get_index_stocks--获取指数成分股) |

## get_individual_entrust

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在交易模块可用 | `get_individual_entrust(stocks=None, data_count=50, start_pos=0, search_direction=1, is_dict=False)` | [原文](original/Ptrade社区.md#get_individual_entrust---获取逐笔委托行情) |
| 国盛 V016 | 该函数在交易模块可用 | `get_individual_entrust(stocks=None, data_count=50, start_pos=0, search_direction=1)` | [原文](original/Ptrade国盛.md#get_individual_entrust-获取逐笔委托行情) |
| 东莞 V041 | 该函数在交易模块可用 | `get_individual_entrust(stocks=None, data_count=50, start_pos=0, search_direction=1)` | [原文](original/Ptrade东莞.md#get_individual_entrust-获取逐笔委托行情) |
| 山西 V03.000 | 该函数在交易模块可用 | `get_individual_entrust(stocks=None, data_count=50, start_pos=0, search_direction=1, is_dict=False)` | [原文](original/Ptrade山西.md#get_individual_entrust--获取逐笔委托行情) |

## get_individual_transaction

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在交易模块可用 | `get_individual_transaction(stocks=None, data_count=50, start_pos=0, search_direction=1, is_dict=False)` | [原文](original/Ptrade社区.md#get_individual_transaction---获取逐笔成交行情) |
| 国盛 V016 | — | — | — |
| 东莞 V041 | 该函数在交易模块可用 | `get_individual_transaction(stocks=None, data_count=50, start_pos=0, search_direction=1)` | [原文](original/Ptrade东莞.md#get_individual_transaction--获取逐笔成交行情) |
| 山西 V03.000 | 该函数在交易模块可用 | `get_individual_transaction(stocks=None, data_count=50, start_pos=0, search_direction=1, is_dict=False)` | [原文](original/Ptrade山西.md#get_individual_transaction---获取逐笔成交行情) |

## get_individual_transcation

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | — | — | — |
| 国盛 V016 | 该函数在交易模块可用 | `get_individual_transcation(stocks=None, data_count=50, start_pos=0, search_direction=1)` | [原文](original/Ptrade国盛.md#get_individual_transcation--获取逐笔成交行情) |
| 东莞 V041 | — | — | — |
| 山西 V03.000 | — | — | — |

## get_industry_stocks

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在研究、回测、交易模块可用 | `get_industry_stocks(industry_code)` | [原文](original/Ptrade社区.md#get_industry_stocks--获取行业成份股) |
| 国盛 V016 | 该函数在研究、回测、交易模块可用 | `get_industry_stocks(industry_code)` | [原文](original/Ptrade国盛.md#get_industry_stocks--获取行业成份股) |
| 东莞 V041 | 该函数在研究、回测、交易模块可用 | `get_industry_stocks(industry_code)` | [原文](original/Ptrade东莞.md#get_industry_stocks--获取行业成份股) |
| 山西 V03.000 | 该函数在研究、回测、交易模块可用 | `get_industry_stocks(industry_code)` | [原文](original/Ptrade山西.md#get_industry_stocks--获取行业成份股) |

## get_instruments

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `get_instruments(contract)` | [原文](original/Ptrade社区.md#get_instruments--获取合约信息) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `get_instruments(contract)` | [原文](original/Ptrade国盛.md#get_instruments--获取合约信息) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `get_instruments(contract)` | [原文](original/Ptrade东莞.md#get_instruments--获取合约信息) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `get_instruments(contract)` | [原文](original/Ptrade山西.md#get_instruments--获取合约信息) |

## get_ipo_stocks

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | — | — | — |
| 国盛 V016 | — | — | — |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用 | `get_ipo_stocks()` | [原文](original/Ptrade东莞.md#get_ipo_stocks---获取当日ipo申购标的) |
| 山西 V03.000 | 该函数仅支持Ptrade客户端可用、仅在股票交易模块可用，对接jz_ufx不支持该函数 | `get_ipo_stocks()` | [原文](original/Ptrade山西.md#get_ipo_stocks---获取当日ipo申购标的) |

## get_lucky_info

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块使用，对接jz_ufx不支持该函数 | `get_lucky_info(start_date, end_date)` | [原文](original/Ptrade社区.md#get_lucky_info---获取历史中签信息) |
| 国盛 V016 | — | — | — |
| 东莞 V041 | — | — | — |
| 山西 V03.000 | 该函数仅在交易模块使用，对接jz_ufx不支持该函数 | `get_lucky_info(start_date, end_date)` | [原文](original/Ptrade山西.md#get_lucky_info---获取历史中签信息) |

## get_margin_assert

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margin_assert()` | [原文](original/Ptrade社区.md#get_margin_assert---信用资产查询) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margin_assert()` | [原文](original/Ptrade国盛.md#get_margin_assert---信用资产查询) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margin_assert()` | [原文](original/Ptrade东莞.md#get_margin_assert---信用资产查询) |
| 山西 V03.000 | — | — | — |

## get_margin_asset

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | — | — | — |
| 国盛 V016 | — | — | — |
| 东莞 V041 | — | — | — |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用。 | `get_margin_asset()` | [原文](original/Ptrade山西.md#get_margin_asset---信用资产查询) |

## get_margin_contract

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margin_contract()` | [原文](original/Ptrade社区.md#get_margin_contract---合约查询) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margin_contract()` | [原文](original/Ptrade国盛.md#get_margin_contract---合约查询) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margin_contract()` | [原文](original/Ptrade东莞.md#get_margin_contract---合约查询) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用。 | `get_margin_contract(compact_source=None)` | [原文](original/Ptrade山西.md#get_margin_contract---合约查询) |

## get_margin_contractreal

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margin_contractreal()` | [原文](original/Ptrade社区.md#get_margin_contractreal---实时合约流水查询) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margin_contractreal()` | [原文](original/Ptrade国盛.md#get_margin_contractreal---实时合约流水查询) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margin_contractreal()` | [原文](original/Ptrade东莞.md#get_margin_contractreal---实时合约流水查询) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用，对接金证集中，金证快订、云订柜台暂不支持该函数。 | `get_margin_contractreal()` | [原文](original/Ptrade山西.md#get_margin_contractreal---实时合约流水查询) |

## get_margin_entrans_amount

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margin_entrans_amount(security)` | [原文](original/Ptrade社区.md#get_margin_entrans_amount---现券还券数量查询) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margin_entrans_amount(security)` | [原文](original/Ptrade国盛.md#get_margin_entrans_amount---现券还券数量查询) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margin_entrans_amount(security)` | [原文](original/Ptrade东莞.md#get_margin_entrans_amount---现券还券数量查询) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用。 | `get_margin_entrans_amount(security, cash_group=None)` | [原文](original/Ptrade山西.md#get_margin_entrans_amount---现券还券数量查询) |

## get_margin_rate

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测模块可用 | `get_margin_rate(transaction_code)` | [原文](original/Ptrade社区.md#get_margin_rate--获取用户设置的保证金比例) |
| 国盛 V016 | 该函数仅在回测模块可用 | `get_margin_rate(transaction_code)` | [原文](original/Ptrade国盛.md#get_margin_rate--获取用户设置的保证金比例) |
| 东莞 V041 | 该函数仅在回测模块可用 | `get_margin_rate(transaction_code)` | [原文](original/Ptrade东莞.md#get_margin_rate--获取用户设置的保证金比例) |
| 山西 V03.000 | 该函数仅在回测模块可用 | `get_margin_rate(transaction_code)` | [原文](original/Ptrade山西.md#get_margin_rate--获取用户设置的保证金比例) |

## get_margincash_close_amount

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margincash_close_amount(security, price=None)` | [原文](original/Ptrade社区.md#get_margincash_close_amount---卖券还款标的最大可卖数量查询) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margincash_close_amount(security, price=None)` | [原文](original/Ptrade国盛.md#get_margincash_close_amount---卖券还款标的最大可卖数量查询) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margincash_close_amount(security, price=None)` | [原文](original/Ptrade东莞.md#get_margincash_close_amount---卖券还款标的最大可卖数量查询) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用。 | `get_margincash_close_amount(security, price=None, cash_group=None)` | [原文](original/Ptrade山西.md#get_margincash_close_amount---卖券还款标的最大可卖数量查询) |

## get_margincash_open_amount

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margincash_open_amount(security, price=None)` | [原文](original/Ptrade社区.md#get_margincash_open_amount---融资标的最大可买数量查询) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margincash_open_amount(security, price=None)` | [原文](original/Ptrade国盛.md#get_margincash_open_amount---融资标的最大可买数量查询) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margincash_open_amount(security, price=None)` | [原文](original/Ptrade东莞.md#get_margincash_open_amount---融资标的最大可买数量查询) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用。 | `get_margincash_open_amount(security, price=None, cash_group=None)` | [原文](original/Ptrade山西.md#get_margincash_open_amount---融资标的最大可买数量查询) |

## get_margincash_stocks

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margincash_stocks()` | [原文](original/Ptrade社区.md#get_margincash_stocks---获取融资标的列表) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margincash_stocks()` | [原文](original/Ptrade国盛.md#get_margincash_stocks---获取融资标的列表) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_margincash_stocks()` | [原文](original/Ptrade东莞.md#get_margincash_stocks---获取融资标的列表) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用，对接顶点HTS柜台暂不支持该函数。 | `get_margincash_stocks()` | [原文](original/Ptrade山西.md#get_margincash_stocks---获取融资标的列表) |

## get_marginsec_close_amount

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_marginsec_close_amount(security, price=None)` | [原文](original/Ptrade社区.md#get_marginsec_close_amount---买券还券标的最大可买数量查询) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_marginsec_close_amount(security, price=None)` | [原文](original/Ptrade国盛.md#get_marginsec_close_amount---买券还券标的最大可买数量查询) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_marginsec_close_amount(security, price=None)` | [原文](original/Ptrade东莞.md#get_marginsec_close_amount---买券还券标的最大可买数量查询) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用。 | `get_marginsec_close_amount(security, price=None, cash_group=None)` | [原文](original/Ptrade山西.md#get_marginsec_close_amount---买券还券标的最大可买数量查询) |

## get_marginsec_open_amount

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_marginsec_open_amount(security, price=None)` | [原文](original/Ptrade社区.md#get_marginsec_open_amount---融券标的最大可卖数量查询) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_marginsec_open_amount(security, price=None)` | [原文](original/Ptrade国盛.md#get_marginsec_open_amount---融券标的最大可卖数量查询) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_marginsec_open_amount(security, price=None)` | [原文](original/Ptrade东莞.md#get_marginsec_open_amount---融券标的最大可卖数量查询) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用。 | `get_marginsec_open_amount(security, price=None, cash_group=None)` | [原文](original/Ptrade山西.md#get_marginsec_open_amount---融券标的最大可卖数量查询) |

## get_marginsec_stocks

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_marginsec_stocks()` | [原文](original/Ptrade社区.md#get_marginsec_stocks---获取融券标的列表) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_marginsec_stocks()` | [原文](original/Ptrade国盛.md#get_marginsec_stocks---获取融券标的列表) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `get_marginsec_stocks()` | [原文](original/Ptrade东莞.md#get_marginsec_stocks---获取融券标的列表) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用，对接顶点HTS柜台暂不支持该函数。 | `get_marginsec_stocks()` | [原文](original/Ptrade山西.md#get_marginsec_stocks---获取融券标的列表) |

## get_market_detail

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在研究、回测、交易模块可用 | `get_market_detail(finance_mic)` | [原文](original/Ptrade社区.md#get_market_detail-获取市场详细信息) |
| 国盛 V016 | 该函数在研究、回测、交易模块可用 | `get_market_detail(finance_mic)` | [原文](original/Ptrade国盛.md#get_market_detail-获取市场详细信息) |
| 东莞 V041 | 该函数在研究、回测、交易模块可用 | `get_market_detail(finance_mic)` | [原文](original/Ptrade东莞.md#get_market_detail-获取市场详细信息) |
| 山西 V03.000 | 该函数在研究、回测、交易模块可用 | `get_market_detail(finance_mic)` | [原文](original/Ptrade山西.md#get_market_detail-获取市场详细信息) |

## get_market_list

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在研究、回测、交易模块可用 | `get_market_list()` | [原文](original/Ptrade社区.md#get_market_list-获取市场列表) |
| 国盛 V016 | 该函数在研究、回测、交易模块可用 | `get_market_list()` | [原文](original/Ptrade国盛.md#get_market_list-获取市场列表) |
| 东莞 V041 | 该函数在研究、回测、交易模块可用 | `get_market_list()` | [原文](original/Ptrade东莞.md#get_market_list-获取市场列表) |
| 山西 V03.000 | 该函数在研究、回测、交易模块可用 | `get_market_list()` | [原文](original/Ptrade山西.md#get_market_list-获取市场列表) |

## get_open_orders

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `get_open_orders(security=None)` | [原文](original/Ptrade社区.md#get_open_orders---获取未完成订单) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `get_open_orders(security=None)` | [原文](original/Ptrade国盛.md#get_open_orders---获取未完成订单) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `get_open_orders(security=None)` | [原文](original/Ptrade东莞.md#get_open_orders---获取未完成订单) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `get_open_orders(security=None)` | [原文](original/Ptrade山西.md#get_open_orders---获取未完成订单) |

## get_opt_contracts

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | — | — | — |
| 国盛 V016 | 该函数在研究、回测、交易模块可用 | `get_opt_contracts(security, date=None)` | [原文](original/Ptrade国盛.md#get_opt_contracts---获取期权标的对应合约列表) |
| 东莞 V041 | 该函数在研究、回测、交易模块可用 | `get_opt_contracts(security, date=None)` | [原文](original/Ptrade东莞.md#get_opt_contracts---获取期权标的对应合约列表) |
| 山西 V03.000 | — | — | — |

## get_opt_last_dates

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | — | — | — |
| 国盛 V016 | 该函数在研究、回测、交易模块可用 | `get_opt_last_dates(security, date=None)` | [原文](original/Ptrade国盛.md#get_opt_last_dates---获取期权标的到期日列表) |
| 东莞 V041 | 该函数在研究、回测、交易模块可用 | `get_opt_last_dates(security, date=None)` | [原文](original/Ptrade东莞.md#get_opt_last_dates---获取期权标的到期日列表) |
| 山西 V03.000 | — | — | — |

## get_opt_objects

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | — | — | — |
| 国盛 V016 | 该函数在研究、回测、交易模块可用 | `get_opt_objects(date=None)` | [原文](original/Ptrade国盛.md#get_opt_objects---获取期权标的列表) |
| 东莞 V041 | 该函数在研究、回测、交易模块可用 | `get_opt_objects(date=None)` | [原文](original/Ptrade东莞.md#get_opt_objects---获取期权标的列表) |
| 山西 V03.000 | — | — | — |

## get_order

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `get_order(order_id)` | [原文](original/Ptrade社区.md#get_order---获取指定订单) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `get_order(order_id)` | [原文](original/Ptrade国盛.md#get_order---获取指定订单) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `get_order(order_id)` | [原文](original/Ptrade东莞.md#get_order---获取指定订单) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `get_order(order_id)` | [原文](original/Ptrade山西.md#get_order---获取指定订单) |

## get_orders

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `get_orders(security=None)` | [原文](original/Ptrade社区.md#get_orders---获取全部订单) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `get_orders(security=None)` | [原文](original/Ptrade国盛.md#get_orders---获取全部订单) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `get_orders(security=None)` | [原文](original/Ptrade东莞.md#get_orders---获取全部订单) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `get_orders(security=None)` | [原文](original/Ptrade山西.md#get_orders---获取全部订单) |

## get_position

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `get_position(security)` | [原文](original/Ptrade社区.md#get_position---获取持仓信息) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `get_position(security)` | [原文](original/Ptrade国盛.md#get_position---获取持仓信息) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `get_position(security)` | [原文](original/Ptrade东莞.md#get_position---获取持仓信息) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `get_position(security)` | [原文](original/Ptrade山西.md#get_position---获取单只标的持仓信息) |

## get_positions

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `get_positions(security)` | [原文](original/Ptrade社区.md#get_positions---获取多支股票持仓信息) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `get_positions(security)` | [原文](original/Ptrade国盛.md#get_positions---获取多支股票持仓信息) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `get_positions(security)` | [原文](original/Ptrade东莞.md#get_positions---获取多支股票持仓信息) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `get_positions(security)` | [原文](original/Ptrade山西.md#get_positions---获取多只标的持仓信息) |

## get_price

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在研究、回测、交易模块可用 | `get_price(security, start_date=None, end_date=None, frequency='1d', fields=None, fq=None, count=None, is_dict=False)` | [原文](original/Ptrade社区.md#get_price---获取历史数据) |
| 国盛 V016 | 该函数在研究、回测、交易模块可用 | `get_price(security, start_date=None, end_date=None, frequency='1d', fields=None, fq=None, count=None)` | [原文](original/Ptrade国盛.md#get_price---获取历史数据) |
| 东莞 V041 | 该函数在研究、回测、交易模块可用 | `get_price(security, start_date=None, end_date=None, frequency='1d', fields=None, fq=None, count=None)` | [原文](original/Ptrade东莞.md#get_price---获取历史数据) |
| 山西 V03.000 | 该函数在研究、回测、交易模块可用 | `get_price(security, start_date=None, end_date=None, frequency='1d', fields=None, fq=None, count=None, is_dict=False)` | [原文](original/Ptrade山西.md#get_price---获取历史数据) |

## get_reits_list

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在研究、回测、交易模块可用 | `get_reits_list(date=None)` | [原文](original/Ptrade社区.md#get_reits_list---获取基础设施公募reits基金代码列表) |
| 国盛 V016 | — | — | — |
| 东莞 V041 | — | — | — |
| 山西 V03.000 | 该函数在研究、回测、交易模块可用 | `get_reits_list(date=None)` | [原文](original/Ptrade山西.md#get_reits_list---获取基础设施公募reits基金代码列表) |

## get_research_path

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数可在回测、交易模块使用 | `get_research_path()` | [原文](original/Ptrade社区.md#get_research_path--获取研究路径) |
| 国盛 V016 | 该函数可在回测、交易模块使用 | `get_research_path()` | [原文](original/Ptrade国盛.md#get_research_path--获取研究路径) |
| 东莞 V041 | 该函数可在回测、交易模块使用 | `get_research_path()` | [原文](original/Ptrade东莞.md#get_research_path--获取研究路径) |
| 山西 V03.000 | 该函数可在回测、交易模块使用 | `get_research_path()` | [原文](original/Ptrade山西.md#get_research_path---获取研究路径) |

## get_snapshot

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块可用 | `get_snapshot(security)` | [原文](original/Ptrade社区.md#get_snapshot---取行情快照) |
| 国盛 V016 | 该函数仅在交易模块可用 | `get_snapshot(security)` | [原文](original/Ptrade国盛.md#get_snapshot---取行情快照) |
| 东莞 V041 | 该函数仅在交易模块可用 | `get_snapshot(security)` | [原文](original/Ptrade东莞.md#get_snapshot---取行情快照) |
| 山西 V03.000 | 该函数仅在交易模块可用 | `get_snapshot(security)` | [原文](original/Ptrade山西.md#get_snapshot---取行情快照) |

## get_sort_msg

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在交易模块可用 | `get_sort_msg(sort_type_grp=None, sort_field_name=None, sort_type=1, data_count=100)` | [原文](original/Ptrade社区.md#get_sort_msg--获取板块行业的涨幅排名) |
| 国盛 V016 | 该函数在交易模块可用 | `get_sort_msg(sort_type_grp=None, sort_field_name=None, sort_type=1, data_count=100)` | [原文](original/Ptrade国盛.md#get_sort_msg--获取板块行业的涨幅排名) |
| 东莞 V041 | 该函数在交易模块可用 | `get_sort_msg(sort_type_grp=None, sort_field_name=None, sort_type=1, data_count=100)` | [原文](original/Ptrade东莞.md#get_sort_msg--获取板块行业的涨幅排名) |
| 山西 V03.000 | 该函数在交易模块可用 | `get_sort_msg(sort_type_grp=None, sort_field_name=None, sort_type=1, data_count=100)` | [原文](original/Ptrade山西.md#get_sort_msg---获取板块行业的快照信息) |

## get_stock_blocks

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在研究、回测、交易模块可用 | `get_stock_blocks(stock_code)` | [原文](original/Ptrade社区.md#get_stock_blocks---获取股票所属板块信息) |
| 国盛 V016 | 该函数在研究、回测、交易模块可用 | `get_stock_blocks(stock_code)` | [原文](original/Ptrade国盛.md#get_stock_blocks---获取股票所属板块信息) |
| 东莞 V041 | 该函数在研究、回测、交易模块可用 | `get_stock_blocks(stock_code)` | [原文](original/Ptrade东莞.md#get_stock_blocks---获取股票所属板块信息) |
| 山西 V03.000 | 该函数在研究、回测、交易模块可用 | `get_stock_blocks(stock_code)` | [原文](original/Ptrade山西.md#get_stock_blocks---获取证券所属板块信息) |

## get_stock_exrights

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在研究、回测、交易模块可用 | `get_stock_exrights(stock_code, date=None)` | [原文](original/Ptrade社区.md#get_stock_exrights---获取股票除权除息信息) |
| 国盛 V016 | 该函数在研究、回测、交易模块可用 | `get_stock_exrights(stock_code, date=None)` | [原文](original/Ptrade国盛.md#get_stock_exrights---获取股票除权除息信息) |
| 东莞 V041 | 该函数在研究、回测、交易模块可用 | `get_stock_exrights(stock_code, date=None)` | [原文](original/Ptrade东莞.md#get_stock_exrights---获取股票除权除息信息) |
| 山西 V03.000 | 该函数在研究、回测、交易模块可用 | `get_stock_exrights(stock_code, date=None)` | [原文](original/Ptrade山西.md#get_stock_exrights---获取证券除权除息信息) |

## get_stock_info

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在研究、回测、交易模块可用 | `get_stock_info(stocks, field=None)` | [原文](original/Ptrade社区.md#get_stock_info---获取股票基础信息) |
| 国盛 V016 | 该函数在研究、回测、交易模块可用 | `get_stock_info(stocks, field=None)` | [原文](original/Ptrade国盛.md#get_stock_info---获取股票基础信息) |
| 东莞 V041 | 该函数在研究、回测、交易模块可用 | `get_stock_info(stocks, field=None)` | [原文](original/Ptrade东莞.md#get_stock_info---获取股票基础信息) |
| 山西 V03.000 | 该函数在研究、回测、交易模块可用 | `get_stock_info(stocks, field=None)` | [原文](original/Ptrade山西.md#get_stock_info---获取证券基础信息) |

## get_stock_name

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在研究、回测、交易模块可用 | `get_stock_name(stocks)` | [原文](original/Ptrade社区.md#get_stock_name---获取股票名称) |
| 国盛 V016 | 该函数在研究、回测、交易模块可用 | `get_stock_name(stocks)` | [原文](original/Ptrade国盛.md#get_stock_name---获取股票名称) |
| 东莞 V041 | 该函数在研究、回测、交易模块可用 | `get_stock_name(stocks)` | [原文](original/Ptrade东莞.md#get_stock_name---获取股票名称) |
| 山西 V03.000 | 该函数在研究、回测、交易模块可用 | `get_stock_name(stocks)` | [原文](original/Ptrade山西.md#get_stock_name---获取证券名称) |

## get_stock_status

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在研究、回测、交易模块可用 | `get_stock_status(stocks, query_type='ST', query_date=None)` | [原文](original/Ptrade社区.md#get_stock_status--获取股票状态信息) |
| 国盛 V016 | 该函数在研究、回测、交易模块可用 | `get_stock_status(stocks, query_type='ST', query_date=None)` | [原文](original/Ptrade国盛.md#get_stock_status--获取股票状态信息) |
| 东莞 V041 | 该函数在研究、回测、交易模块可用 | `get_stock_status(stocks, query_type='ST', query_date=None)` | [原文](original/Ptrade东莞.md#get_stock_status--获取股票状态信息) |
| 山西 V03.000 | 该函数在研究、回测、交易模块可用 | `get_stock_status(stocks, query_type='ST', query_date=None)` | [原文](original/Ptrade山西.md#get_stock_status---获取证券状态信息) |

## get_tick_direction

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在交易模块可用 | `get_tick_direction(symbols=None, query_date=0, start_pos=0, search_direction=1, data_count=50)` | [原文](original/Ptrade社区.md#get_tick_direction-获取分时成交行情) |
| 国盛 V016 | 该函数在交易模块可用 | `get_tick_direction(symbols=None, query_date=0, start_pos=0, search_direction=1, data_count=50)` | [原文](original/Ptrade国盛.md#get_tick_direction-获取分时成交行情) |
| 东莞 V041 | 该函数在交易模块可用 | `get_tick_direction(symbols=None, query_date=0, start_pos=0, search_direction=1, data_count=50)` | [原文](original/Ptrade东莞.md#get_tick_direction-获取分时成交行情) |
| 山西 V03.000 | 该函数在交易模块可用 | `get_tick_direction(symbols=None, query_date=0, start_pos=0, search_direction=1, data_count=50, is_dict=False)` | [原文](original/Ptrade山西.md#get_tick_direction--获取分时成交行情) |

## get_trade_days

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在研究、回测、交易模块可用 | `get_trade_days(start_date=None, end_date=None, count=None)` | [原文](original/Ptrade社区.md#get_trade_days---获取指定范围交易日期) |
| 国盛 V016 | 该函数在研究、回测、交易模块可用 | `get_trade_days(start_date=None, end_date=None, count=None)` | [原文](original/Ptrade国盛.md#get_trade_days---获取指定范围交易日期) |
| 东莞 V041 | 该函数在研究、回测、交易模块可用 | `get_trade_days(start_date=None, end_date=None, count=None)` | [原文](original/Ptrade东莞.md#get_trade_days---获取指定范围交易日期) |
| 山西 V03.000 | 该函数在研究、回测、交易模块可用 | `get_trade_days(start_date=None, end_date=None, count=None)` | [原文](original/Ptrade山西.md#get_trade_days---获取指定范围交易日期) |

## get_trade_name

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块使用 | `get_trade_name()` | [原文](original/Ptrade社区.md#get_trade_name--获取交易名称) |
| 国盛 V016 | 该函数仅在交易模块使用 | `get_trade_name()` | [原文](original/Ptrade国盛.md#get_trade_name--获取交易名称) |
| 东莞 V041 | 该函数仅在交易模块使用 | `get_trade_name()` | [原文](original/Ptrade东莞.md#get_trade_name--获取交易名称) |
| 山西 V03.000 | 该函数仅在交易模块使用 | `get_trade_name()` | [原文](original/Ptrade山西.md#get_trade_name---获取交易名称) |

## get_trades

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `get_trades()` | [原文](original/Ptrade社区.md#get_trades---获取当日成交订单) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `get_trades()` | [原文](original/Ptrade国盛.md#get_trades---获取当日成交订单) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `get_trades()` | [原文](original/Ptrade东莞.md#get_trades---获取当日成交订单) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `get_trades()` | [原文](original/Ptrade山西.md#get_trades---获取当日成交订单) |

## get_trades_file

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测模块可用 | `get_trades_file(save_path='')` | [原文](original/Ptrade社区.md#get_trades_file--获取对账数据文件) |
| 国盛 V016 | 该函数仅在回测模块可用 | `get_trades_file(save_path='')` | [原文](original/Ptrade国盛.md#get_trades_file--获取对账数据文件) |
| 东莞 V041 | 该函数仅在回测模块可用 | `get_trades_file(save_path='')` | [原文](original/Ptrade东莞.md#get_trades_file--获取对账数据文件) |
| 山西 V03.000 | 该函数仅在回测模块可用 | `get_trades_file(save_path='')` | [原文](original/Ptrade山西.md#get_trades_file---获取对账数据文件) |

## get_trading_day

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在研究、回测、交易模块可用 | `get_trading_day(day)` | [原文](original/Ptrade社区.md#get_trading_day---获取交易日期) |
| 国盛 V016 | 该函数在研究、回测、交易模块可用 | `get_trading_day(day)` | [原文](original/Ptrade国盛.md#get_trading_day---获取交易日期) |
| 东莞 V041 | 该函数在研究、回测、交易模块可用 | `get_trading_day(day)` | [原文](original/Ptrade东莞.md#get_trading_day---获取交易日期) |
| 山西 V03.000 | 该函数在研究、回测、交易模块可用 | `get_trading_day(day)` | [原文](original/Ptrade山西.md#get_trading_day---获取交易日期) |

## get_trading_day_by_date

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | — | — | — |
| 国盛 V016 | — | — | — |
| 东莞 V041 | — | — | — |
| 山西 V03.000 | 该函数在研究、回测、交易模块可用 | `get_trading_day_by_date(query_date, day=0)` | [原文](original/Ptrade山西.md#get_trading_day_by_date---按日期获取指定交易日) |

## get_trend_data

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数在研究、回测、交易模块可用 | `get_trend_data(date=None, stocks=None, market=None)` | [原文](original/Ptrade社区.md#get_trend_data---获取集中竞价期间代码数据) |
| 国盛 V016 | — | — | — |
| 东莞 V041 | — | — | — |
| 山西 V03.000 | 该函数在研究、回测、交易模块可用 | `get_trend_data(date=None, stocks=None, market=None)` | [原文](original/Ptrade山西.md#get_trend_data---获取集中竞价期间代码数据) |

## get_underlying_code

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | — | — | — |
| 国盛 V016 | — | — | — |
| 东莞 V041 | — | — | — |
| 山西 V03.000 | 该函数在交易模块可用 | `get_underlying_code(symbols)` | [原文](original/Ptrade山西.md#get_underlying_code---获取证券的关联代码) |

## get_user_name

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `get_user_name()` | [原文](original/Ptrade社区.md#get_user_name--获取登录终端的资金账号) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `get_user_name()` | [原文](original/Ptrade国盛.md#get_user_name--获取登录终端的资金账号) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `get_user_name()` | [原文](original/Ptrade东莞.md#get_user_name--获取登录终端的资金账号) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `get_user_name(login_account=True)` | [原文](original/Ptrade山西.md#get_user_name---获取登录终端的资金账号) |

## handle_data

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `handle_data(context, data)` | [原文](original/Ptrade社区.md#handle_data必选) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `handle_data(context, data)` | [原文](original/Ptrade国盛.md#handle_data必选) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `handle_data(context, data)` | [原文](original/Ptrade东莞.md#handle_data必选) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `handle_data(context, data)` | [原文](original/Ptrade山西.md#handle_data必选) |

## initialize

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `initialize(context)` | [原文](original/Ptrade社区.md#initialize必选) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `initialize(context)` | [原文](original/Ptrade国盛.md#initialize必选) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `initialize(context)` | [原文](original/Ptrade东莞.md#initialize必选) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `initialize(context)` | [原文](original/Ptrade山西.md#initialize必选) |

## ipo_stocks_order

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块可用 | `ipo_stocks_order(market_type=None, black_stocks=None)` | [原文](original/Ptrade社区.md#ipo_stocks_order---新股一键申购) |
| 国盛 V016 | 该函数仅在交易模块可用 | `ipo_stocks_order(market_type=None, black_stocks=None)` | [原文](original/Ptrade国盛.md#ipo_stocks_order---新股一键申购) |
| 东莞 V041 | 该函数仅在交易模块可用 | `ipo_stocks_order(market_type=None, black_stocks=None)` | [原文](original/Ptrade东莞.md#ipo_stocks_order---新股一键申购) |
| 山西 V03.000 | 该函数仅在交易模块可用，对接jz_ufx不支持该函数 | `ipo_stocks_order(submarket_type=None, black_stocks=None)` | [原文](original/Ptrade山西.md#ipo_stocks_order---新股一键申购) |

## is_trade

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用。 | `is_trade()` | [原文](original/Ptrade社区.md#is_trade-业务代码场景判断) |
| 国盛 V016 | 该函数仅在回测、交易模块可用。 | `is_trade()` | [原文](original/Ptrade国盛.md#is_trade-业务代码场景判断) |
| 东莞 V041 | 该函数仅在回测、交易模块可用。 | `is_trade()` | [原文](original/Ptrade东莞.md#is_trade-业务代码场景判断) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用。 | `is_trade()` | [原文](original/Ptrade山西.md#is_trade-业务代码场景判断) |

## log

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用。 | `log(content)` | [原文](original/Ptrade社区.md#log-日志记录) |
| 国盛 V016 | 该函数仅在回测、交易模块可用。 | `log(content)` | [原文](original/Ptrade国盛.md#log-日志记录) |
| 东莞 V041 | 该函数仅在回测、交易模块可用。 | `log(content)` | [原文](original/Ptrade东莞.md#log-日志记录) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用。 | `log(content)` | [原文](original/Ptrade山西.md#log-日志记录) |

## margin_trade

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用，仅在两融回测、两融交易模块可用。 | `margin_trade(security, amount, limit_price=None, market_type=None)` | [原文](original/Ptrade社区.md#margin_trade---担保品买卖) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用，仅在两融回测、两融交易模块可用。 | `margin_trade(security, amount, limit_price=None, market_type=None)` | [原文](original/Ptrade国盛.md#margin_trade---担保品买卖) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用，仅在两融回测、两融交易模块可用。 | `margin_trade(security, amount, limit_price=None, market_type=None)` | [原文](original/Ptrade东莞.md#margin_trade---担保品买卖) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用，仅在两融回测、两融交易模块可用。 | `margin_trade(security, amount, limit_price=None, market_type=None)` | [原文](original/Ptrade山西.md#margin_trade---担保品买卖) |

## margincash_close

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `margincash_close(security, amount, limit_price=None)` | [原文](original/Ptrade社区.md#margincash_close---卖券还款) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `margincash_close(security, amount, limit_price=None)` | [原文](original/Ptrade国盛.md#margincash_close---卖券还款) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `margincash_close(security, amount, limit_price=None)` | [原文](original/Ptrade东莞.md#margincash_close---卖券还款) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用。 | `margincash_close(security, amount, limit_price=None, market_type=None, cash_group=None)` | [原文](original/Ptrade山西.md#margincash_close---卖券还款) |

## margincash_direct_refund

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `margincash_direct_refund(value)` | [原文](original/Ptrade社区.md#margincash_direct_refund---直接还款) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `margincash_direct_refund(value)` | [原文](original/Ptrade国盛.md#margincash_direct_refund---直接还款) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `margincash_direct_refund(value)` | [原文](original/Ptrade东莞.md#margincash_direct_refund---直接还款) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用。 | `margincash_direct_refund(value, cash_group=None)` | [原文](original/Ptrade山西.md#margincash_direct_refund---直接还款) |

## margincash_open

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `margincash_open(security, amount, limit_price=None, market_type=None)` | [原文](original/Ptrade社区.md#margincash_open---融资买入) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `margincash_open(security, amount, limit_price=None, market_type=None)` | [原文](original/Ptrade国盛.md#margincash_open---融资买入) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `margincash_open(security, amount, limit_price=None, market_type=None)` | [原文](original/Ptrade东莞.md#margincash_open---融资买入) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用。 | `margincash_open(security, amount, limit_price=None, market_type=None, cash_group=None)` | [原文](original/Ptrade山西.md#margincash_open---融资买入) |

## marginsec_close

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `marginsec_close(security, amount, limit_price=None)` | [原文](original/Ptrade社区.md#marginsec_close---买券还券) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `marginsec_close(security, amount, limit_price=None)` | [原文](original/Ptrade国盛.md#marginsec_close---买券还券) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `marginsec_close(security, amount, limit_price=None)` | [原文](original/Ptrade东莞.md#marginsec_close---买券还券) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用。 | `marginsec_close(security, amount, limit_price=None, market_type=None, cash_group=None)` | [原文](original/Ptrade山西.md#marginsec_close---买券还券) |

## marginsec_direct_refund

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `marginsec_direct_refund(security, amount)` | [原文](original/Ptrade社区.md#marginsec_direct_refund---直接还券) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `marginsec_direct_refund(security, amount)` | [原文](original/Ptrade国盛.md#marginsec_direct_refund---直接还券) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `marginsec_direct_refund(security, amount)` | [原文](original/Ptrade东莞.md#marginsec_direct_refund---直接还券) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用。 | `marginsec_direct_refund(security, amount, cash_group=None)` | [原文](original/Ptrade山西.md#marginsec_direct_refund---直接还券) |

## marginsec_open

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `marginsec_open(security, amount, limit_price=None)` | [原文](original/Ptrade社区.md#marginsec_open---融券卖出) |
| 国盛 V016 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `marginsec_open(security, amount, limit_price=None)` | [原文](original/Ptrade国盛.md#marginsec_open---融券卖出) |
| 东莞 V041 | 该函数仅支持Ptrade客户端可用，仅在两融交易模块可用。 | `marginsec_open(security, amount, limit_price=None)` | [原文](original/Ptrade东莞.md#marginsec_open---融券卖出) |
| 山西 V03.000 | 该函数仅支持PTrade客户端可用，仅在两融交易模块可用。 | `marginsec_open(security, amount, limit_price=None, cash_group=None)` | [原文](original/Ptrade山西.md#marginsec_open---融券卖出) |

## market_fund_transfer

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在股票交易模块可用 | `market_fund_transfer(exchange_type, occur_balance)` | [原文](original/Ptrade社区.md#market_fund_transfer-市场间资金调拨) |
| 国盛 V016 | — | — | — |
| 东莞 V041 | — | — | — |
| 山西 V03.000 | 该函数仅在股票交易模块可用 | `market_fund_transfer(exchange_type, occur_balance)` | [原文](original/Ptrade山西.md#market_fund_transfer-市场间资金调拨) |

## on_order_response

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块可用 | `on_order_response(context, order_list)` | [原文](original/Ptrade社区.md#on_order_response---委托主推可选) |
| 国盛 V016 | 该函数仅在交易模块可用 | `on_order_response(context, order_list)` | [原文](original/Ptrade国盛.md#on_order_response---委托主推可选) |
| 东莞 V041 | 该函数仅在交易模块可用 | `on_order_response(context, order_list)` | [原文](original/Ptrade东莞.md#on_order_response---委托主推可选) |
| 山西 V03.000 | 该函数仅在交易模块可用，对接jz_ufx不支持该函数 | `on_order_response(context, order_list)` | [原文](original/Ptrade山西.md#on_order_response可选-委托主推) |

## on_trade_response

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | — | — | — |
| 国盛 V016 | — | — | — |
| 东莞 V041 | — | — | — |
| 山西 V03.000 | 该函数仅在交易模块可用 | `on_trade_response(context, trade_list)` | [原文](original/Ptrade山西.md#on_trade_response可选-成交主推) |

## open_prepared

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | — | — | — |
| 国盛 V016 | 该函数仅在交易模块可用 | `open_prepared(contract, amount, limit_price=None)` | [原文](original/Ptrade国盛.md#open_prepared---备兑开仓) |
| 东莞 V041 | 该函数仅在交易模块可用 | `open_prepared(contract, amount, limit_price=None)` | [原文](original/Ptrade东莞.md#open_prepared---备兑开仓) |
| 山西 V03.000 | — | — | — |

## option_covered_lock

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | — | — | — |
| 国盛 V016 | 该函数仅在交易模块可用 | `option_covered_lock(code, amount)` | [原文](original/Ptrade国盛.md#option_covered_lock---期权标的备兑锁定) |
| 东莞 V041 | 该函数仅在交易模块可用 | `option_covered_lock(code, amount)` | [原文](original/Ptrade东莞.md#option_covered_lock---期权标的备兑锁定) |
| 山西 V03.000 | — | — | — |

## option_covered_unlock

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | — | — | — |
| 国盛 V016 | 该函数仅在交易模块可用 | `option_covered_unlock(code, amount)` | [原文](original/Ptrade国盛.md#option_covered_unlock---期权标的备兑解锁) |
| 东莞 V041 | 该函数仅在交易模块可用 | `option_covered_unlock(code, amount)` | [原文](original/Ptrade东莞.md#option_covered_unlock---期权标的备兑解锁) |
| 山西 V03.000 | — | — | — |

## option_exercise

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | — | — | — |
| 国盛 V016 | 该函数仅在交易模块可用 | `option_exercise(contract, amount)` | [原文](original/Ptrade国盛.md#option_exercise---行权) |
| 东莞 V041 | 该函数仅在交易模块可用 | `option_exercise(contract, amount)` | [原文](original/Ptrade东莞.md#option_exercise---行权) |
| 山西 V03.000 | — | — | — |

## order

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `order(security, amount, limit_price=None)` | [原文](original/Ptrade社区.md#order-按数量买卖) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `order(security, amount, limit_price=None)` | [原文](original/Ptrade国盛.md#order-按数量买卖) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `order(security, amount, limit_price=None)` | [原文](original/Ptrade东莞.md#order-按数量买卖) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `order(security, amount, limit_price=None)` | [原文](original/Ptrade山西.md#order-按数量买卖) |

## order_market

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块可用 | `order_market(security, amount, market_type, limit_price=None)` | [原文](original/Ptrade社区.md#order_market---按市价进行委托) |
| 国盛 V016 | 该函数仅在交易模块可用 | `order_market(security, amount, market_type, limit_price=None)` | [原文](original/Ptrade国盛.md#order_market---按市价进行委托) |
| 东莞 V041 | 该函数仅在交易模块可用 | `order_market(security, amount, market_type, limit_price=None)` | [原文](original/Ptrade东莞.md#order_market---按市价进行委托) |
| 山西 V03.000 | 该函数仅在交易模块可用 | `order_market(security, amount, market_type, limit_price=None)` | [原文](original/Ptrade山西.md#order_market---按市价进行委托) |

## order_target

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `order_target(security, amount, limit_price=None)` | [原文](original/Ptrade社区.md#order_target---指定目标数量买卖) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `order_target(security, amount, limit_price=None)` | [原文](original/Ptrade国盛.md#order_target---指定目标数量买卖) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `order_target(security, amount, limit_price=None)` | [原文](original/Ptrade东莞.md#order_target---指定目标数量买卖) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `order_target(security, amount, limit_price=None)` | [原文](original/Ptrade山西.md#order_target---指定目标数量买卖) |

## order_target_value

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `order_target_value(security, value, limit_price=None)` | [原文](original/Ptrade社区.md#order_target_value---指定持仓市值买卖) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `order_target_value(security, value, limit_price=None)` | [原文](original/Ptrade国盛.md#order_target_value---指定持仓市值买卖) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `order_target_value(security, value, limit_price=None)` | [原文](original/Ptrade东莞.md#order_target_value---指定持仓市值买卖) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `order_target_value(security, value, limit_price=None)` | [原文](original/Ptrade山西.md#order_target_value---指定持仓市值买卖) |

## order_tick

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块可用 | `order_tick(sid, amount, priceGear='1', limit_price=None)` | [原文](original/Ptrade社区.md#order_tick---tick行情触发买卖) |
| 国盛 V016 | 该函数仅在交易模块可用 | `order_tick(sid, amount, priceGear='1', limit_price=None)` | [原文](original/Ptrade国盛.md#order_tick---tick行情触发买卖) |
| 东莞 V041 | 该函数仅在交易模块可用 | `order_tick(sid, amount, priceGear='1', limit_price=None)` | [原文](original/Ptrade东莞.md#order_tick---tick行情触发买卖) |
| 山西 V03.000 | 该函数仅在交易模块可用 | `order_tick(sid, amount, priceGear='1', limit_price=None)` | [原文](original/Ptrade山西.md#order_tick---tick行情触发买卖) |

## order_value

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `order_value(security, value, limit_price=None)` | [原文](original/Ptrade社区.md#order_value---指定目标价值买卖) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `order_value(security, value, limit_price=None)` | [原文](original/Ptrade国盛.md#order_value---指定目标价值买卖) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `order_value(security, value, limit_price=None)` | [原文](original/Ptrade东莞.md#order_value---指定目标价值买卖) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `order_value(security, value, limit_price=None)` | [原文](original/Ptrade山西.md#order_value---指定目标价值买卖) |

## permission_test

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块可用 | `permission_test(account=None, end_date=None)` | [原文](original/Ptrade社区.md#permission_test-权限校验) |
| 国盛 V016 | 该函数仅在交易模块可用 | `permission_test(account=None, end_date=None)` | [原文](original/Ptrade国盛.md#permission_test-权限校验) |
| 东莞 V041 | 该函数仅在交易模块可用 | `permission_test(account=None, end_date=None)` | [原文](original/Ptrade东莞.md#permission_test-权限校验) |
| 山西 V03.000 | 该函数仅在交易模块可用 | `permission_test(account=None, end_date=None)` | [原文](original/Ptrade山西.md#permission_test-权限校验) |

## run_daily

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `run_daily(context, func, time='9:31')` | [原文](original/Ptrade社区.md#run_daily-按日周期处理) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `run_daily(context, func, time='9:31')` | [原文](original/Ptrade国盛.md#run_daily-按日周期处理) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `run_daily(context, func, time='9:31')` | [原文](original/Ptrade东莞.md#run_daily-按日周期处理) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `run_daily(context, func, time='9:31')` | [原文](original/Ptrade山西.md#run_daily-按日周期处理) |

## run_interval

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块可用 | `run_interval(context, func, seconds=10)` | [原文](original/Ptrade社区.md#run_interval---按设定周期处理) |
| 国盛 V016 | 该函数仅在交易模块可用 | `run_interval(context, func, seconds=10)` | [原文](original/Ptrade国盛.md#run_interval---按设定周期处理) |
| 东莞 V041 | 该函数仅在交易模块可用 | `run_interval(context, func, seconds=10)` | [原文](original/Ptrade东莞.md#run_interval---按设定周期处理) |
| 山西 V03.000 | 该函数仅在交易模块可用 | `run_interval(context, func, seconds=10, interval_timer_ranges="")` | [原文](original/Ptrade山西.md#run_interval---按设定周期处理) |

## sell_close

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `sell_close(contract, amount, limit_price=None, close_today=False)` | [原文](original/Ptrade社区.md#sell_close---多平) |
| 国盛 V016 | 该函数仅在交易模块可用 | `sell_close(contract, amount, limit_price=None)` | [原文](original/Ptrade国盛.md#sell_close---权利仓平仓) |
| 国盛 V016 同名变体 | 该函数仅在回测、交易模块可用 | `sell_close(contract, amount, limit_price=None, close_today=False)` | [原文](original/Ptrade国盛.md#sell_close---多平) |
| 东莞 V041 | 该函数仅在交易模块可用 | `sell_close(contract, amount, limit_price=None)` | [原文](original/Ptrade东莞.md#sell_close---权利仓平仓) |
| 东莞 V041 同名变体 | 该函数仅在回测、交易模块可用 | `sell_close(contract, amount, limit_price=None, close_today=False)` | [原文](original/Ptrade东莞.md#sell_close---多平) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `sell_close(contract, amount, limit_price=None, close_today=False)` | [原文](original/Ptrade山西.md#sell_close---多平) |

## sell_open

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `sell_open(contract, amount, limit_price=None)` | [原文](original/Ptrade社区.md#sell_open---空开) |
| 国盛 V016 | 该函数仅在交易模块可用 | `sell_open(contract, amount, limit_price=None)` | [原文](original/Ptrade国盛.md#sell_open---义务仓开仓) |
| 国盛 V016 同名变体 | 该函数仅在回测、交易模块可用 | `sell_open(contract, amount, limit_price=None)` | [原文](original/Ptrade国盛.md#sell_open---空开) |
| 东莞 V041 | 该函数仅在交易模块可用 | `sell_open(contract, amount, limit_price=None)` | [原文](original/Ptrade东莞.md#sell_open---义务仓开仓) |
| 东莞 V041 同名变体 | 该函数仅在回测、交易模块可用 | `sell_open(contract, amount, limit_price=None)` | [原文](original/Ptrade东莞.md#sell_open---空开) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `sell_open(contract, amount, limit_price=None)` | [原文](original/Ptrade山西.md#sell_open---空开) |

## send_email

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块可用。 | `send_email(send_email_info, get_email_info, smtp_code, info='', path='', subject='')` | [原文](original/Ptrade社区.md#send_email---发送邮箱信息) |
| 国盛 V016 | 该函数仅在交易模块可用。 | `send_email(send_email_info, get_email_info, smtp_code, info='', path='', subject='')` | [原文](original/Ptrade国盛.md#send_email---发送邮箱信息) |
| 东莞 V041 | 该函数仅在交易模块可用。 | `send_email(send_email_info, get_email_info, smtp_code, info='', path='', subject='')` | [原文](original/Ptrade东莞.md#send_email---发送邮箱信息) |
| 山西 V03.000 | 该函数仅在交易模块可用。 | `send_email(send_email_info, get_email_info, smtp_code, info='', path='', subject='')` | [原文](original/Ptrade山西.md#send_email---发送邮箱信息) |

## send_qywx

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块可用。 | `send_qywx(corp_id, secret, agent_id, info='', path='', toparty='', touser= '', totag= '')` | [原文](original/Ptrade社区.md#send_qywx---发送企业微信信息) |
| 国盛 V016 | — | — | — |
| 东莞 V041 | 该函数仅在交易模块可用。 | `send_qywx(corp_id, secret, agent_id, info='', path='', toparty='', touser= '', totag= '')` | [原文](original/Ptrade东莞.md#send_qywx---发送企业微信信息) |
| 山西 V03.000 | 该函数仅在交易模块可用。 | `send_qywx(corp_id, secret, agent_id, info='', path='', toparty='', touser='', totag='')` | [原文](original/Ptrade山西.md#send_qywx---发送企业微信信息) |

## set_benchmark

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `set_benchmark(sids)` | [原文](original/Ptrade社区.md#set_benchmark-设置基准) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `set_benchmark(sids)` | [原文](original/Ptrade国盛.md#set_benchmark-设置基准) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `set_benchmark(sids)` | [原文](original/Ptrade东莞.md#set_benchmark-设置基准) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `set_benchmark(sids)` | [原文](original/Ptrade山西.md#set_benchmark-设置基准) |

## set_commission

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测模块可用 | `set_commission(commission_ratio=0.0003, min_commission=5.0, type="STOCK")` | [原文](original/Ptrade社区.md#set_commission-设置佣金费率) |
| 国盛 V016 | 该函数仅在回测模块可用 | `set_commission(commission_ratio=0.0003, min_commission=5.0, type="STOCK")` | [原文](original/Ptrade国盛.md#set_commission-设置佣金费率) |
| 东莞 V041 | 该函数仅在回测模块可用 | `set_commission(commission_ratio=0.0003, min_commission=5.0, type="STOCK")` | [原文](original/Ptrade东莞.md#set_commission-设置佣金费率) |
| 山西 V03.000 | 该函数仅在回测模块可用 | `set_commission(commission_ratio=0.0003, min_commission=5.0, type="STOCK")` | [原文](original/Ptrade山西.md#set_commission-设置佣金费率) |

## set_email_info

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块可用 | `set_email_info(email_address, smtp_code, email_subject)` | [原文](original/Ptrade社区.md#set_email_info-设置邮件信息) |
| 国盛 V016 | — | — | — |
| 东莞 V041 | — | — | — |
| 山西 V03.000 | 该函数仅在交易模块可用 | `set_email_info(email_address, smtp_code, email_subject)` | [原文](original/Ptrade山西.md#set_email_info-设置邮件信息) |

## set_fixed_slippage

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测模块可用 | `set_fixed_slippage(fixedslippage=0.0)` | [原文](original/Ptrade社区.md#set_fixed_slippage-设置固定滑点) |
| 国盛 V016 | 该函数仅在回测模块可用 | `set_fixed_slippage(fixedslippage=0.0)` | [原文](original/Ptrade国盛.md#set_fixed_slippage-设置固定滑点) |
| 东莞 V041 | 该函数仅在回测模块可用 | `set_fixed_slippage(fixedslippage=0.0)` | [原文](original/Ptrade东莞.md#set_fixed_slippage-设置固定滑点) |
| 山西 V03.000 | 该函数仅在回测模块可用 | `set_fixed_slippage(fixedslippage=0.0)` | [原文](original/Ptrade山西.md#set_fixed_slippage-设置固定滑点) |

## set_future_commission

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测模块可用 | `set_future_commission(transaction_code, commission)` | [原文](original/Ptrade社区.md#set_future_commission---设置期货手续费) |
| 国盛 V016 | 该函数仅在回测模块可用 | `set_future_commission(transaction_code, commission)` | [原文](original/Ptrade国盛.md#set_future_commission---设置期货手续费) |
| 东莞 V041 | 该函数仅在回测模块可用 | `set_future_commission(transaction_code, commission)` | [原文](original/Ptrade东莞.md#set_future_commission---设置期货手续费) |
| 山西 V03.000 | 该函数仅在回测模块可用 | `set_future_commission(transaction_code, commission)` | [原文](original/Ptrade山西.md#set_future_commission---设置期货手续费) |

## set_limit_mode

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测模块可用 | `set_limit_mode(limit_mode='LIMIT')` | [原文](original/Ptrade社区.md#set_limit_mode-设置成交数量限制模式) |
| 国盛 V016 | 该函数仅在回测模块可用 | `set_limit_mode(limit_mode='LIMIT')` | [原文](original/Ptrade国盛.md#set_limit_mode-设置成交数量限制模式) |
| 东莞 V041 | 该函数仅在回测模块可用 | `set_limit_mode(limit_mode='LIMIT')` | [原文](original/Ptrade东莞.md#set_limit_mode-设置成交数量限制模式) |
| 山西 V03.000 | 该函数仅在回测模块可用 | `set_limit_mode(limit_mode='LIMIT')` | [原文](original/Ptrade山西.md#set_limit_mode-设置成交数量限制模式) |

## set_margin_rate

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `set_margin_rate(transaction_code, margin_rate)` | [原文](original/Ptrade社区.md#set_margin_rate---设置期货保证金比例) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `set_margin_rate(transaction_code, margin_rate)` | [原文](original/Ptrade国盛.md#set_margin_rate---设置期货保证金比例) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `set_margin_rate(transaction_code, margin_rate)` | [原文](original/Ptrade东莞.md#set_margin_rate---设置期货保证金比例) |
| 山西 V03.000 | 该函数仅在回测模块可用 | `set_margin_rate(transaction_code, margin_rate)` | [原文](original/Ptrade山西.md#set_margin_rate---设置期货保证金比例) |

## set_parameters

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在交易模块可用 | `set_parameters(**kwargs)` | [原文](original/Ptrade社区.md#set_parameters---设置策略配置参数) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `set_parameters(**kwargs)` | [原文](original/Ptrade国盛.md#set_parameters---设置策略配置参数) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `set_parameters(**kwargs)` | [原文](original/Ptrade东莞.md#set_parameters---设置策略配置参数) |
| 山西 V03.000 | 该函数仅在交易模块可用 | `set_parameters(**kwargs)` | [原文](original/Ptrade山西.md#set_parameters---设置策略配置参数) |

## set_slippage

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测模块可用 | `set_slippage(slippage=0.1)` | [原文](original/Ptrade社区.md#set_slippage-设置滑点) |
| 国盛 V016 | 该函数仅在回测模块可用 | `set_slippage(slippage=0.001)` | [原文](original/Ptrade国盛.md#set_slippage-设置滑点) |
| 东莞 V041 | 该函数仅在回测模块可用 | `set_slippage(slippage=0.001)` | [原文](original/Ptrade东莞.md#set_slippage-设置滑点) |
| 山西 V03.000 | 该函数仅在回测模块可用 | `set_slippage(slippage=0.001)` | [原文](original/Ptrade山西.md#set_slippage-设置滑点) |

## set_universe

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测、交易模块可用 | `set_universe(security_list)` | [原文](original/Ptrade社区.md#set_universe-设置股票池) |
| 国盛 V016 | 该函数仅在回测、交易模块可用 | `set_universe(security_list)` | [原文](original/Ptrade国盛.md#set_universe-设置股票池) |
| 东莞 V041 | 该函数仅在回测、交易模块可用 | `set_universe(security_list)` | [原文](original/Ptrade东莞.md#set_universe-设置股票池) |
| 山西 V03.000 | 该函数仅在回测、交易模块可用 | `set_universe(security_list)` | [原文](original/Ptrade山西.md#set_universe-设置股票池) |

## set_volume_ratio

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测模块可用 | `set_volume_ratio(volume_ratio=0.25)` | [原文](original/Ptrade社区.md#set_volume_ratio-设置成交比例) |
| 国盛 V016 | 该函数仅在回测模块可用 | `set_volume_ratio(volume_ratio=0.25)` | [原文](original/Ptrade国盛.md#set_volume_ratio-设置成交比例) |
| 东莞 V041 | 该函数仅在回测模块可用 | `set_volume_ratio(volume_ratio=0.25)` | [原文](original/Ptrade东莞.md#set_volume_ratio-设置成交比例) |
| 山西 V03.000 | 该函数仅在回测模块可用 | `set_volume_ratio(volume_ratio=0.25)` | [原文](original/Ptrade山西.md#set_volume_ratio-设置成交比例) |

## set_yesterday_position

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅在回测模块可用 | `set_yesterday_position(poslist)` | [原文](original/Ptrade社区.md#set_yesterday_position--设置底仓) |
| 国盛 V016 | 该函数仅在回测模块可用 | `set_yesterday_position(poslist)` | [原文](original/Ptrade国盛.md#set_yesterday_position--设置底仓) |
| 东莞 V041 | 该函数仅在回测模块可用 | `set_yesterday_position(poslist)` | [原文](original/Ptrade东莞.md#set_yesterday_position--设置底仓) |
| 山西 V03.000 | 该函数仅在回测模块可用 | `set_yesterday_position(poslist)` | [原文](original/Ptrade山西.md#set_yesterday_position---设置底仓) |

## tick_data

| 版本 | 使用场景 | 原文签名 | 详情 |
|---|---|---|---|
| 社区 V005 | 该函数仅交易模块可用 | `tick_data(context, data)` | [原文](original/Ptrade社区.md#tick_data可选) |
| 国盛 V016 | 该函数仅交易模块可用 | `tick_data(context, data)` | [原文](original/Ptrade国盛.md#tick_data可选) |
| 东莞 V041 | 该函数仅交易模块可用 | `tick_data(context, data)` | [原文](original/Ptrade东莞.md#tick_data可选) |
| 山西 V03.000 | 该函数仅交易模块可用 | `tick_data(context, data)` | [原文](original/Ptrade山西.md#tick_data可选) |
