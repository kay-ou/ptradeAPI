# Ptrade API Documentation Project

**[English](README.md)** | **[中文](README_CN.md)** | **[Deutsch](README_DE.md)**

---

**Complete documentation library for Ptrade quantitative trading API** - Detailed comparative analysis and usage guide based on four main versions

> **Recommended: SimTradeDesk** - A professional desktop environment designed for Ptrade strategy developers, providing Ptrade-compatible APIs, strategy editor, backtesting system, parameter optimizer, and more. No Python environment setup required - just download, install, and start using. For details, visit **[SimTradeDesk](http://github.com/kay-ou/SimTradeDesk)**.

> For official access instructions and processes related to Ptrade interfaces, please send a private message, and I will provide a reference path "containing only official information sources".
> Ptrade Developer QQ Group: 590529320

## 🌐 API Documentation Language Versions

- [Chinese API Documentation](docs/api-reference/README.md)
- [English API Documentation](docs/api-reference-en/README.md)

## 🎯 Project Introduction

Ptrade is a quantitative trading API platform developed by Hundsun Electronics, adopted and customized by multiple securities firms. This project organizes complete documentation for four main versions, including:

- **Shanxi Securities version** (PBOXQT1.0V202202.03.000)
- **Dongguan Securities version** (PBOXQT1.0V202202.01.041)
- **Guosheng Securities version** (PBOXQT1.0V202202.01.016)
- **Community-maintained version** (PBOXQT1.0V202202.00.005)

## ✨ Project Features

### 📊 Version Comparison Based on Actual API Documentation
- Discover technical differences by comparing real API documentation of four versions
- Detailed analysis of specific differences in function calls and return values
- Provide upgrade guides and compatibility recommendations

### 🔍 Complete Function Classification and Index
- Organize all API interfaces by function category
- Clearly mark support status for each version
- Provide a complete strategy example library

### 💡 Practical Best Practices
- Best practices based on official QA documentation
- Performance optimization and stability suggestions
- Error handling and debugging techniques

### 📚 Rich Learning Resources
- Complete strategy examples from basic to advanced
- Detailed financial data API documentation
- Useful links and learning resource summaries

## 🚀 Quick Start

### 1. Choose Your Version
Select the corresponding version based on your brokerage environment:

| Brokerage | Archived version |
|---|---|
| Shanxi Securities | PBOXQT1.0V202202.03.000 |
| Dongguan Securities | PBOXQT1.0V202202.01.041 |
| Guosheng Securities | PBOXQT1.0V202202.01.016 |
| Community | PBOXQT1.0V202202.00.005 |

👉 **Unsure which to choose?** Check the [Version Selection Guide](docs/getting-started/README.md) or [Detailed Version Comparison](docs/versions/comparison.md)

### 2. Choose Your Entry Point Based on Your Needs

#### 🎓 I'm a beginner, want to learn
- [📖 Getting Started Guide](docs/getting-started/) - Learn Ptrade from scratch
- [💡 Strategy Examples](docs/examples.md) - Learn from actual code
- [📚 Complete Documentation Navigation](docs/) - Documentation library main entry

#### 🔍 I need to check API interfaces
- [📋 API Reference Documentation](docs/api-reference/) - Complete API interface descriptions and navigation
- [🔖 API Classification Index](docs/api-classification.md) - Function-based interface quick reference
- [📊 Industry Concept Data](docs/industry-concept-data.md) - Industry classification and concept sector data

#### ⚖️ I need to compare version differences
- [🔍 Version Difference Comparison](docs/version-differences.md) - Main technical difference analysis
- [📊 Version Details](docs/versions/) - Complete version feature comparison and selection guide
- [📄 Original Documentation](docs/original/) - Complete original API documentation for all four versions

#### ❓ I encountered a problem
- [🔧 Advanced Features and FAQ](docs/advanced/) - Common questions, support libraries, version changes, etc.
- [❓ Frequently Asked Questions](docs/advanced/faq.md) - Detailed problem troubleshooting guide

## 📁 Documentation Structure

```
docs/
├── README.md              # 📚 Documentation library main entry
├── api-index.md           # API name / version index
├── getting-started/       # 🎓 Getting started guide
│   ├── README.md          # Getting started navigation
│   ├── quick-start.md     # Quick start
│   └── ...               # Other getting started documents
├── api-reference/         # 📋 API reference documentation
│   ├── README.md          # API documentation homepage and navigation
│   ├── stock-trading.md   # Stock trading interfaces
│   ├── market-data.md     # Market data interfaces
│   ├── technical-indicators.md # Technical indicator interfaces
│   └── ...               # Other API module documentation
├── examples.md           # 💡 Strategy example library
├── api-classification.md  # 🔖 API classification index
├── industry-concept-data.md # 📊 Industry concept classification data
├── versions/              # ⚖️ Version information and comparison
│   ├── README.md          # Version selection guide
│   ├── api-inventory.json # Generated version inventory
│   ├── comparison.md # Feature comparison table
│   └── ...               # Other version documents
├── version-differences.md # 🔍 Version difference comparison
├── original/              # 📄 Original documentation
│   ├── README.md          # Original documentation navigation
│   ├── Ptrade社区.md      # Community version original documentation
│   ├── Ptrade国盛.md      # Guosheng version original documentation
│   └── ...               # Other original documents
└── advanced/              # 🔧 Advanced features
    ├── README.md          # Advanced features navigation
    ├── faq.md            # Frequently asked questions
    └── ...               # Other advanced documents
```

## 🔍 Verified Version Differences

- All four archived versions document string `Order.status` and built-in MACD, KDJ, RSI and CCI indicators.
- Multi-stock history/price containers and `is_dict` parameters differ by version and Python environment.
- API spelling, allowed calling stages and financial query parameters require version-specific checks.
- Where declarations and examples conflict, the comparison preserves the uncertainty.

Use the [API name index](docs/api-index.md) for signatures and original sections, and the [four-version comparison](docs/versions/comparison.md) for behavioral differences.

## 📖 Usage Guide

### 🎯 Navigation by Role

#### New Users
1. **Understand the basics** → [Getting Started Guide](docs/getting-started/)
2. **Learn from code** → [Strategy Examples](docs/examples.md)
3. **Find interfaces** → [API Reference](docs/api-reference/)

#### Developers
1. **View complete API** → [API Reference Documentation](docs/api-reference/)
2. **Learn best practices** → [Strategy Examples](docs/examples.md)
3. **Handle version compatibility** → [Version Difference Comparison](docs/version-differences.md)

#### Operations Personnel
1. **Understand platform limitations** → [Version Difference Explanation](docs/version-differences.md)
2. **Solve common problems** → [FAQ](docs/advanced/faq.md)
3. **View support libraries** → [Advanced Features](docs/advanced/)

## 📚 Learning Resources

- [Strategy Example Library](docs/examples.md) - Complete examples from basic to advanced
- [Advanced Features](docs/advanced/) - Common questions, support libraries, version changes

## 🤝 Contribution Guide

This project is based on publicly available API documentation collation. Contributions are welcome:

1. **Report errors**: Submit an Issue to report documentation errors
2. **Add content**: Submit a PR to add new strategy examples or best practices
3. **Version updates**: Help update API differences for new versions

## ⚠️ Disclaimer

- This project is for learning and research purposes only
- All strategy examples are for reference only, please fully test before live trading
- Specific API functions are subject to actual deployment by each brokerage
- Investment involves risks, trading requires caution

## 📄 License

This project uses the MIT License - see the [LICENSE](LICENSE) file for details

---

> **Last updated**: December 2026
> **Maintenance status**: Actively maintained
> **Documentation version**: Based on actual API documentation collation of four main versions