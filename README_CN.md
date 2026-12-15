# Ptrade API 文档项目

**[中文](README_CN.md)** | **[English](README.md)** | **[Deutsch](README_DE.md)**

---

**Ptrade量化交易API的完整文档库** - 基于四个主要版本的详细对比分析和使用指南

> **推荐使用 SimTradeDesk** - 为 Ptrade 策略开发者打造的专业桌面环境，提供 Ptrade 兼容的 API、策略编辑器、回测系统、参数优化器等功能，无需 Python 环境配置，下载安装即可使用。详情请访问 **[SimTradeDesk](http://github.com/kay-ou/SimTradeDesk)**。

> 另外如需了解与 Ptrade 接口相关的官方接入说明与流程，请私信，我会提供"仅含官方信息来源"的参考路径。
> Ptrade开发者圈QQ群590529320

## 🌐 API 文档语言版本

- [中文 API 文档](docs/api-reference/README.md)
- [English API Documentation](docs/api-reference-en/README.md)

## 🎯 项目简介

Ptrade是由恒生电子开发的量化交易API平台，被多家券商采用并进行定制化部署。本项目整理了四个主要版本的完整文档，包括：

- **山西证券版本** (PBOXQT1.0V202202.03.000)
- **东莞证券版本** (PBOXQT1.0V202202.01.041)
- **国盛证券版本** (PBOXQT1.0V202202.01.016)
- **社区维护版本** (PBOXQT1.0V202202.00.005)

## ✨ 项目特色

### 📊 基于实际API文档的版本对比
- 通过对比四个版本的真实API文档发现技术差异
- 详细分析函数调用和返回值的具体差异
- 提供升级指南和兼容性建议

### 🔍 完整的功能分类和索引
- 按功能分类整理所有API接口
- 清晰标注各版本的支持情况
- 提供完整的策略示例库

### 💡 实用的最佳实践
- 基于官方QA文档的最佳实践
- 性能优化和稳定性建议
- 错误处理和调试技巧

### 📚 丰富的学习资源
- 从基础到高级的完整策略示例
- 详细的财务数据API文档
- 有用链接和学习资源汇总

## 🚀 快速开始

### 1. 选择您的版本
根据您使用的券商环境选择对应版本：

| 券商 | 存档版本号 |
|---|---|
| 山西证券 | PBOXQT1.0V202202.03.000 |
| 东莞证券 | PBOXQT1.0V202202.01.041 |
| 国盛证券 | PBOXQT1.0V202202.01.016 |
| 社区 | PBOXQT1.0V202202.00.005 |

👉 **不确定选哪个？** 查看 [版本选择指南](docs/getting-started/README.md) 或 [详细版本对比](docs/versions/comparison.md)

### 2. 根据您的需求选择入口

#### 🎓 我是新手，想学习
- [📖 入门指南](docs/getting-started/) - 从零开始学习Ptrade
- [💡 策略示例](docs/examples.md) - 看实际代码学习
- [📚 完整文档导航](docs/) - 文档库总入口

#### 🔍 我要查API接口
- [📋 API参考文档](docs/api-reference/) - 完整的API接口说明和导航
- [🔖 API分类索引](docs/api-classification.md) - 按功能分类的接口速查表
- [📊 行业概念数据](docs/industry-concept-data.md) - 行业分类和概念板块数据

#### ⚖️ 我要对比版本差异
- [🔍 版本差异对比](docs/version-differences.md) - 主要技术差异分析
- [📊 版本详细信息](docs/versions/) - 完整的版本功能对比和选择指南
- [📄 原始文档](docs/original/) - 四个版本的完整原始API文档

#### ❓ 我遇到了问题
- [🔧 高级功能和FAQ](docs/advanced/) - 常见问题、支持库、版本变更等
- [❓ 常见问题解答](docs/advanced/faq.md) - 详细的问题排查指南

## 📁 文档结构

```
docs/
├── README.md              # 📚 文档库总入口
├── api-index.md           # API name / version index
├── getting-started/       # 🎓 入门指南
│   ├── README.md          # 入门导航
│   ├── quick-start.md     # 快速开始
│   └── ...               # 其他入门文档
├── api-reference/         # 📋 API参考文档
│   ├── README.md          # API文档主页和导航
│   ├── stock-trading.md   # 股票交易接口
│   ├── market-data.md     # 市场数据接口
│   ├── technical-indicators.md # 技术指标接口
│   └── ...               # 其他API模块文档
├── examples.md           # 💡 策略示例库
├── api-classification.md  # 🔖 API分类索引
├── industry-concept-data.md # 📊 行业概念分类数据
├── versions/              # ⚖️ 版本信息和对比
│   ├── README.md          # 版本选择指南
│   ├── api-inventory.json # Generated version inventory
│   ├── comparison.md # 功能对比表
│   └── ...               # 其他版本文档
├── version-differences.md # 🔍 版本差异对比
├── original/              # 📄 原始文档
│   ├── README.md          # 原始文档导航
│   ├── Ptrade社区.md      # 社区版本原始文档
│   ├── Ptrade国盛.md      # 国盛版本原始文档
│   └── ...               # 其他原始文档
└── advanced/              # 🔧 高级功能
    ├── README.md          # 高级功能导航
    ├── faq.md            # 常见问题解答
    └── ...               # 其他高级文档
```

## 🔍 已核实的版本差异

- 四份存档都将 `Order.status` 定义为字符串，并列出 MACD、KDJ、RSI、CCI 技术指标。
- 多股票行情返回结构、`is_dict` 参数随券商版本和 Python 环境而变化。
- 接口拼写、允许调用阶段、财务查询参数需要逐版本核对。
- 原文声明与示例存在冲突时，保留冲突说明，不推断唯一行为。

通过 [API 名称索引](docs/api-index.md) 查看签名和原文段落，通过 [四版本对照](docs/versions/comparison.md) 查看行为差异。

## 📖 使用指南

### 🎯 按角色导航

#### 新手用户
1. **了解基础** → [入门指南](docs/getting-started/)
2. **看代码学习** → [策略示例](docs/examples.md)
3. **查找接口** → [API参考](docs/api-reference/)

#### 开发者
1. **查看完整API** → [API参考文档](docs/api-reference/)
2. **学习最佳实践** → [策略示例](docs/examples.md)
3. **处理版本兼容** → [版本差异对比](docs/version-differences.md)

#### 运维人员
1. **了解平台限制** → [版本差异说明](docs/version-differences.md)
2. **解决常见问题** → [FAQ问答](docs/advanced/faq.md)
3. **查看支持库** → [高级功能](docs/advanced/)

## 📚 学习资源

- [策略示例库](docs/examples.md) - 从基础到高级的完整示例
- [高级功能](docs/advanced/) - 常见问题、支持库、版本变动

## 🤝 贡献指南

本项目基于公开的API文档整理，欢迎贡献：

1. **发现错误**: 提交Issue报告文档错误
2. **补充内容**: 提交PR添加新的策略示例或最佳实践
3. **版本更新**: 帮助更新新版本的API差异

## ⚠️ 免责声明

- 本项目仅用于学习和研究目的
- 所有策略示例仅供参考，实盘交易请充分测试
- 具体API功能以各券商实际部署为准
- 投资有风险，交易需谨慎

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

---

> **最后更新**: 2026年12月
> **维护状态**: 活跃维护中
> **文档版本**: 基于四个主要版本的实际API文档整理
