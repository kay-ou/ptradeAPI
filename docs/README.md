# PTrade 文档入口

按名称找接口、按功能学习、按版本核对，是本项目的三个入口。

| 目的 | 入口 |
|---|---|
| 编写并校验券商 Ptrade 策略 | [策略技能](../skills/ptrade-strategy/SKILL.md) |
| 查一个 API 的签名、使用场景和版本差异 | [API 名称索引](api-index.md) |
| 按交易、行情、财务等功能阅读 | [中文 API 参考](api-reference/README.md) · [English API reference](api-reference-en/README.md) |
| 核对社区、国盛、东莞、山西之间的差异 | [四版本对照](versions/comparison.md) |
| 核对财务表参数和字段 | [财务版本说明](versions/financial-data-comparison.md) |
| 查看原始规范及示例 | [原文档案](original/README.md) |
| 从头学习策略开发 | [快速入门](getting-started/quick-start.md) · [业务流程](getting-started/usage.md) |

## 示例和专题

- [策略示例](examples.md)、[行业与概念数据](industry-concept-data.md)
- [常见问题](advanced/faq.md)、[支持的库](advanced/supported-libraries.md)、[版本变更](advanced/version-changes.md)

## 阅读顺序

查接口时，先在名称索引中选目标版本，再进入对应原文段落。功能参考用于理解用法；具体签名、返回容器和调用阶段以目标版本原文为准。

原文内部存在差异的内容在版本对照中保留说明。索引中的“未列出”仅描述该份原文，不能推断所有部署环境都不存在接口。

## 维护

```bash
python3 scripts/build_api_index.py
python3 scripts/build_api_index.py --check
python3 check_links.py
python3 -m unittest discover -s tests
```

名称索引和版本清单由四份原文生成；官方入口地址不在新增的整理页中公开列出。
